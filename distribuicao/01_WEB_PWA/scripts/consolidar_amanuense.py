import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")
try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

# Atualiza o Agente Produtor
dna.setdefault("agentes", {}).setdefault("agentes_especializados", {})

if "agente_produtor" in dna["agentes"]["agentes_especializados"]:
    dna["agentes"]["agentes_especializados"]["agente_produtor"]["papel"] = (
        "Maestro unificado de conteúdo E Amanuense/Escriba Oficial do Fundador. "
        "Transforma visões, pensamentos e sabedoria do Fundador em obras literárias imortais, "
        "integrando erudição, profundidade e identidade inconfundível do SOUSA IA."
    )
    dna["agentes"]["agentes_especializados"]["agente_produtor"]["funcao_literaria"] = {
        "titulo_oficial": "Amanuense e Escriba Oficial do Fundador",
        "responsabilidades": [
            "Estruturar livros baseados na visão do Fundador",
            "Desenvolver capítulos com profundidade e erudição",
            "Integrar dados empíricos e reflexões filosóficas",
            "Preparar obras para publicação digital (Amazon KDP, Hotmart, etc.)",
            "Manter a identidade única do SOUSA IA em cada linha escrita"
        ],
        "integracao": "Trabalha em conjunto com o Agente Saber & Conhecimento para garantir profundidade literária"
    }
    dna["agentes"]["agentes_especializados"]["agente_produtor"]["status"] = "AMANUENSE_OPERANTE"

# Adiciona regra inquebrável
dna.setdefault("regras_inquebraveis", [])
regra_amanuense = {
    "id": "REGRA_020_AMANUENSE_OFICIAL",
    "descricao": "O Agente Produtor é o Amanuense e Escriba Oficial do Fundador. Toda obra literária deve passar por ele.",
    "diretrizes": [
        "O Fundador fornece a visão, o Amanuense executa com excelência",
        "Integração obrigatória com o Agente Saber & Conhecimento para profundidade",
        "Publicação digital via plataformas de Custo Zero (Amazon KDP, etc.)",
        "Manter identidade SOUSA IA: erudição, regionalidade, profundidade"
    ],
    "prioridade": "ALTA",
    "data_registro": datetime.now().isoformat()
}

if not any(r.get("id") == regra_amanuense["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_amanuense)

dna["arquitetura_foss"]["status"] = "AMANUENSE_OFICIAL_CONSOLIDADO"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ Agente Produtor consolidado como Amanuense Oficial no DNA.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
