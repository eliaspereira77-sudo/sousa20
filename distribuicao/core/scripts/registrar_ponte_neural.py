import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")
try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

dna.setdefault("agentes", {}).setdefault("agentes_especializados", {})

# Registra a Ponte Neural como capacidade oficial
dna["agentes"]["agentes_especializados"]["sousaileon_bridge"] = {
    "nome": "Ponte Neural Observer-Sousaileon",
    "arquivo": "utils/sousaileon_bridge.py",
    "status": "EXISTENTE_E_OPERANTE",
    "papel": "Conectar olhos (Observer) ao braço (Sousaileon) para ação automática. Ver → Decidir → Agir.",
    "hierarquia": "Integra Agente Observador + SOUSAILEON sob comando do Orquestrador",
    "capacidades": [
        "Abrir aplicativos (Chrome, Excel, Word, etc.)",
        "Criar arquivos na Área de Trabalho",
        "Copiar conteúdo para clipboard",
        "Executar scripts Python",
        "Resumir contexto visual",
        "Processar texto (integração com LLM)",
        "Verificar arquivos recentes"
    ]
}

# Adiciona regra inquebrável
dna.setdefault("regras_inquebraveis", [])
regra_ponte = {
    "id": "REGRA_012_PONTE_NEURAL_VISAO_ACAO",
    "descricao": "SOUSA IA deve SEMPRE sincronizar visão (Observer) com ação (Sousaileon) para operação autônoma.",
    "acao_obrigatoria": "Ver contexto → Decidir ação → Executar via Sousaileon → Registrar resultado",
    "prioridade": "CRITICA",
    "data_registro": datetime.now().isoformat()
}

if not any(r.get("id") == regra_ponte["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_ponte)

dna["arquitetura_foss"]["status"] = "PONTE_NEURAL_OBSERVER_SOUSAILEON_ATIVA"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ Ponte Neural registrada no DNA.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
