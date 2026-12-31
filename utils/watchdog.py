"""
SOUSA 2.0 - Watchdog de Integridade
Monitora arquivos críticos e restaura automaticamente se corrompidos.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.safe_io import safe_read_json, is_json_valid, get_backup_path
from utils.logger import setup_logger

logger = setup_logger("Watchdog")

ARQUIVOS_CRITICOS = [
    "SOUSA_MEMORIA_DNA.json",
    "SOUSA_COFRE_CHAVES.json",
    "SOUSA_MASTER_INDEX.md"
]

def verificar_todos():
    resultados = {}
    for arquivo in ARQUIVOS_CRITICOS:
        path = Path(arquivo)
        if not path.exists():
            resultados[arquivo] = "AUSENTE"
            continue
        
        if is_json_valid(path):
            resultados[arquivo] = "VÁLIDO"
        else:
            logger.warning(f"Corrupção detectada em {arquivo}. Tentando restauração...")
            backup_dir = get_backup_path(path).parent
            if backup_dir.exists():
                backups = sorted(backup_dir.glob(f"{path.stem}_*{path.suffix}"), reverse=True)
                for backup in backups:
                    try:
                        import shutil
                        shutil.copy2(backup, path)
                        if is_json_valid(path):
                            resultados[arquivo] = "RESTAURADO"
                            logger.info(f"✅ {arquivo} restaurado de {backup.name}")
                            break
                    except Exception:
                        continue
                else:
                    resultados[arquivo] = "CORROMPIDO_SEM_BACKUP"
            else:
                resultados[arquivo] = "CORROMPIDO_SEM_BACKUP"
    
    return resultados

if __name__ == "__main__":
    print("\n🛡️ WATCHDOG DE INTEGRIDADE SOUSA 2.0")
    print("="*50)
    resultados = verificar_todos()
    for arquivo, status in resultados.items():
        emoji = "✅" if status in ["VÁLIDO", "RESTAURADO"] else "❌"
        print(f"  {emoji} {arquivo}: {status}")
    print("="*50)
