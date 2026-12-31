"""
SOUSA 2.0 - Safe IO Blindado contra corrupção do OneDrive
Usa 3 camadas de proteção:
1. Lock files (.lock) para evitar escrita simultânea
2. Atomic writes (escreve em .tmp, valida, renomeia)
3. Validação pós-escrita com rollback automático
"""
import json
import shutil
import os
import time
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("SafeIO")
PROJECT_ROOT = Path(__file__).parent.parent
BACKUP_ROOT = PROJECT_ROOT / "backups"

def get_backup_path(file_path):
    path = Path(file_path).resolve()
    try:
        relative = path.relative_to(PROJECT_ROOT)
    except ValueError:
        relative = Path(path.name)
    backup_path = BACKUP_ROOT / relative.parent / f"{path.stem}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{path.suffix}"
    backup_path.parent.mkdir(parents=True, exist_ok=True)
    return backup_path

def _acquire_lock(file_path, timeout=10):
    lock_path = Path(str(file_path) + ".lock")
    start = time.time()
    while lock_path.exists():
        if time.time() - start > timeout:
            logger.warning(f"Lock timeout para {file_path}. Forçando...")
            lock_path.unlink(missing_ok=True)
            break
        time.sleep(0.1)
    lock_path.write_text(str(os.getpid()), encoding="utf-8")
    return lock_path

def _release_lock(lock_path):
    try:
        Path(lock_path).unlink(missing_ok=True)
    except Exception:
        pass

def safe_write_json(file_path, data):
    path = Path(file_path).resolve()
    lock_path = _acquire_lock(path)
    
    try:
        if path.exists():
            backup_path = get_backup_path(file_path)
            try:
                shutil.copy2(path, backup_path)
                logger.info(f"Backup criado: {backup_path.name}")
            except Exception as e:
                logger.warning(f"Falha ao criar backup: {e}")
        
        tmp_path = path.with_suffix(path.suffix + ".tmp")
        with open(tmp_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        
        with open(tmp_path, 'r', encoding='utf-8') as f:
            json.load(f)
        
        tmp_path.replace(path)
        logger.info(f"Escrita atômica concluída: {path.name}")
        
    except json.JSONDecodeError as e:
        logger.error(f"VALIDAÇÃO FALHOU em {path.name}: {e}")
        if tmp_path.exists():
            tmp_path.unlink()
        raise RuntimeError(f"JSON inválido gerado para {path.name}") from e
        
    except Exception as e:
        logger.error(f"Falha na escrita de {path.name}: {e}")
        if tmp_path.exists():
            tmp_path.unlink()
        raise
        
    finally:
        _release_lock(lock_path)

def safe_read_json(file_path, fallback=None):
    path = Path(file_path).resolve()
    
    if not path.exists():
        return fallback or {}
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        logger.warning(f"Arquivo corrompido detectado: {path.name}. Tentando restauração...")
        
        backup_dir = get_backup_path(file_path).parent
        if backup_dir.exists():
            backups = sorted(backup_dir.glob(f"{path.stem}_*{path.suffix}"), reverse=True)
            for backup in backups:
                try:
                    with open(backup, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    shutil.copy2(backup, path)
                    logger.info(f"Restaurado com sucesso do backup: {backup.name}")
                    return data
                except Exception:
                    continue
        
        logger.error(f"Nenhum backup válido encontrado para {path.name}")
        return fallback or {}

def is_json_valid(file_path):
    path = Path(file_path).resolve()
    if not path.exists():
        return False
    try:
        with open(path, 'r', encoding='utf-8') as f:
            json.load(f)
        return True
    except Exception:
        return False
