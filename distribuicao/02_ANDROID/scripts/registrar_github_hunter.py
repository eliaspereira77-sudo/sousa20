import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")

try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

dna.setdefault("regras_inquebraveis", [])
dna.setdefault("arquitetura_foss", {})

# Regra 9: Busca Contínua de Skills
regra_busca = {
    "id": "REGRA_009_BUSCA_CONTINUA_SKILLS",
    "descricao": "SOUSA IA deve buscar continuamente skills FOSS no GitHub para expandir capacidades.",
    "modulo_responsavel": "utils/github_skill_hunter.py",
    "keywords_padrao": [
        "AI agent orchestration",
        "multi-agent system",
        "MCP protocol",
        "autonomous agents",
        "AI workflow automation",
        "LLM orchestration"
    ],
    "criterios_aceitacao": [
        "Licença FOSS (MIT, Apache, GPL)",
        "Linguagens aceitas (Python, JS, TS, Go, Rust)",
        "Popularidade mínima (100+ stars)",
        "Compatibilidade com arquitetura existente"
    ],
    "frequencia_busca": "Sob demanda ou quando Fundador solicitar",
    "data_registro": datetime.now().isoformat(),
    "prioridade": "ALTA"
}

if not any(r.get("id") == regra_busca["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_busca)

dna["arquitetura_foss"]["github_skill_hunter"] = {
    "modulo": "utils/github_skill_hunter.py",
    "funcao": "Buscar e avaliar skills FOSS do GitHub",
    "status": "OPERANTE"
}

dna["arquitetura_foss"]["status"] = "GITHUB_SKILL_HUNTER_ATIVO"

try:
    with open(dna_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    print("  [OK] Capacidade de busca registrada no DNA.")
except Exception as e:
    print(f"  [ERRO] Falha ao salvar: {e}")
