"""
SOUSA 2.0 - Módulo de Segurança Blindado (utils/security.py)
Função: Proteger dados sensíveis, validar integridade e auditar ações.
Princípios: Carga Zero, Soberania Digital, Memória Blindada.
"""
import json
import hashlib
import os
import time
from pathlib import Path
from datetime import datetime
from cryptography.fernet import Fernet
from utils.logger import setup_logger

logger = setup_logger("Security")

class SecurityManager:
    def __init__(self):
        self.cofre_path = Path("SOUSA_COFRE_CHAVES.json")
        self.dna_path = Path("SOUSA_MEMORIA_DNA.json")
        self.audit_log_path = Path("07_LOG/security_audit.json")
        self.hashes_path = Path("data/file_hashes.json")
        
        # Gera ou carrega chave de criptografia
        self.key_path = Path("data/.encryption_key")
        self.cipher = self._inicializar_criptografia()
        
        logger.info("SecurityManager inicializado. Blindagem ativa.")

    def _inicializar_criptografia(self):
        """Inicializa o sistema de criptografia."""
        if self.key_path.exists():
            with open(self.key_path, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            self.key_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.key_path, 'wb') as f:
                f.write(key)
            # Restringe permissões do arquivo de chave (apenas leitura/escrita do dono)
            try:
                os.chmod(self.key_path, 0o600)
            except:
                pass  # Windows não suporta chmod da mesma forma
        
        return Fernet(key)

    def criptografar(self, dados):
        """Criptografa dados sensíveis."""
        if isinstance(dados, dict):
            dados = json.dumps(dados, ensure_ascii=False)
        dados_bytes = dados.encode('utf-8')
        return self.cipher.encrypt(dados_bytes).decode('utf-8')

    def descriptografar(self, dados_criptografados):
        """Descriptografa dados sensíveis."""
        try:
            dados_bytes = dados_criptografados.encode('utf-8')
            dados_descriptografados = self.cipher.decrypt(dados_bytes).decode('utf-8')
            return json.loads(dados_descriptografados)
        except Exception as e:
            logger.error(f"Falha na descriptografia: {e}")
            return None

    def calcular_hash(self, arquivo_path):
        """Calcula hash SHA256 de um arquivo."""
        try:
            sha256_hash = hashlib.sha256()
            with open(arquivo_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(chunk)
            return sha256_hash.hexdigest()
        except Exception as e:
            logger.error(f"Erro ao calcular hash de {arquivo_path}: {e}")
            return None

    def registrar_hash(self, arquivo_path):
        """Registra o hash de um arquivo crítico."""
        hash_atual = self.calcular_hash(arquivo_path)
        if hash_atual:
            hashes = self._carregar_hashes()
            hashes[str(arquivo_path)] = {
                "hash": hash_atual,
                "timestamp": datetime.now().isoformat()
            }
            self._salvar_hashes(hashes)
            logger.info(f"Hash registrado para: {arquivo_path}")
            return True
        return False

    def verificar_integridade(self, arquivo_path):
        """Verifica se o hash do arquivo corresponde ao registrado."""
        hashes = self._carregar_hashes()
        arquivo_str = str(arquivo_path)
        
        if arquivo_str not in hashes:
            logger.warning(f"Hash não registrado para: {arquivo_path}")
            return "NAO_REGISTRADO"
        
        hash_atual = self.calcular_hash(arquivo_path)
        hash_registrado = hashes[arquivo_str]["hash"]
        
        if hash_atual == hash_registrado:
            return "INTEGRO"
        else:
            logger.error(f"INTEGRIDADE COMPROMETIDA: {arquivo_path}")
            return "CORROMPIDO"

    def auditar_acao(self, acao, detalhes=None):
        """Registra uma ação no log de auditoria."""
        audit_log = self._carregar_audit_log()
        
        entrada = {
            "timestamp": datetime.now().isoformat(),
            "acao": acao,
            "detalhes": detalhes or {},
            "usuario": os.getenv("USERNAME", "desconhecido")
        }
        
        audit_log.append(entrada)
        self._salvar_audit_log(audit_log)
        logger.info(f"Auditoria: {acao}")

    def sanitizar_entrada(self, texto):
        """Sanitiza entrada de texto para evitar injeção."""
        if not isinstance(texto, str):
            return str(texto)
        
        # Remove caracteres perigosos
        texto = texto.replace("<", "&lt;").replace(">", "&gt;")
        texto = texto.replace("&", "&amp;").replace('"', "&quot;")
        
        # Limita comprimento
        return texto[:10000]

    def _carregar_hashes(self):
        """Carrega hashes registrados."""
        try:
            if self.hashes_path.exists():
                with open(self.hashes_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return {}

    def _salvar_hashes(self, hashes):
        """Salva hashes registrados."""
        self.hashes_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.hashes_path, 'w', encoding='utf-8') as f:
            json.dump(hashes, f, indent=4, ensure_ascii=False)

    def _carregar_audit_log(self):
        """Carrega log de auditoria."""
        try:
            if self.audit_log_path.exists():
                with open(self.audit_log_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_audit_log(self, audit_log):
        """Salva log de auditoria."""
        self.audit_log_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.audit_log_path, 'w', encoding='utf-8') as f:
            json.dump(audit_log, f, indent=4, ensure_ascii=False)

SECURITY = SecurityManager()
