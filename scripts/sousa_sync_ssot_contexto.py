import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path.cwd()
SSOT_PATH = BASE_DIR / "config" / "DIRETRIZ_SSOT_SOUSA_SPHERE.json"
VAULT_PATH = BASE_DIR / "config" / "jarvis_memory_vault.json"

ssot = json.loads(SSOT_PATH.read_text(encoding="utf-8"))
vault = json.loads(VAULT_PATH.read_text(encoding="utf-8")) if VAULT_PATH.exists() else {}

vault["fundador"] = "Elias Pereira de Sousa"
vault["projetos"] = ["SOUSA 2.0", "SOUSA Sphere", "Sousa 20 Cronos", "Tecnologia Viva"]
vault["nomes_proibidos"] = ["SOUSA Connect", "Souza Connect"]
vault["diretriz_ssot_projetos"] = ssot["projetos_ativos_oficiais"]
vault["ultima_sincronia_ssot"] = datetime.now().isoformat(timespec="seconds")
VAULT_PATH.write_text(json.dumps(vault, indent=2, ensure_ascii=False), encoding="utf-8")

for nome_manifesto in ["SOUSA_JARVIS_MANIFESTO.json", "SOUSA_RUNTIME_MANIFEST.json"]:
    caminho = BASE_DIR / nome_manifesto
    dados = json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else {"ecossistema": "SOUSA 2.0", "modulos": {}}
    dados["projetos_ssot"] = ssot["projetos_ativos_oficiais"]
    dados["arquivo_ssot_mestre"] = "config/DIRETRIZ_SSOT_SOUSA_SPHERE.json"
    dados["atualizado_em"] = datetime.now().isoformat(timespec="seconds")
    caminho.write_text(json.dumps(dados, indent=2, ensure_ascii=False), encoding="utf-8")

print("SUCESSO_SSOT: Cofre e manifestos atualizados sem perda de dados anteriores.")
