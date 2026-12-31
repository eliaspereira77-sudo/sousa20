import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")
try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

# Atualiza Agente Produtor
dna.setdefault("agentes", {}).setdefault("agentes_especializados", {})

if "agente_produtor" in dna["agentes"]["agentes_especializados"]:
    dna["agentes"]["agentes_especializados"]["agente_produtor"]["funcao_literaria"]["filtro_voz"] = {
        "modulo": "utils/literary_voice_filter.py",
        "autor_oficial": "Elias Pereira de Sousa",
        "garantias": [
            "Sem marcas d'água de IA",
            "Sem linguagem mecânica ou genérica",
            "Voz autêntica e erudita",
            "Autoria exclusiva do Fundador"
        ]
    }

# Adiciona regra inquebrável
dna.setdefault("regras_inquebraveis", [])
regra_autoria = {
    "id": "REGRA_022_AUTORIA_EXCLUSIVA_ELIAS_PEREIRA",
    "descricao": "Toda obra literária produzida pelo Amanuense deve ter autoria EXCLUSIVA de Elias Pereira de Sousa, sem marcas d'água ou linguagem de IA.",
    "diretrizes_supremas": [
        "O autor oficial é Elias Pereira de Sousa, NUNCA a IA",
        "Proibido qualquer menção a 'modelo de linguagem', 'IA', 'algoritmo' no texto final",
        "Proibido marcas d'água de OpenAI, Anthropic, Google, etc.",
        "O texto deve ter voz humana, autêntica, com erudição e profundidade",
        "O Filtro de Voz (utils/literary_voice_filter.py) deve ser aplicado ANTES de qualquer publicação"
    ],
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

if not any(r.get("id") == regra_autoria["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_autoria)

dna["arquitetura_foss"]["status"] = "AUTORIA_EXCLUSIVA_ELIAS_PEREIRA_DE_SOUSA"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_022 (Autoria Exclusiva) registrada no DNA.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
