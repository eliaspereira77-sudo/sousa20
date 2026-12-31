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

regra_excelencia = {
    "id": "REGRA_017_PROTOCOLO_DE_EXCELENCIA_E_COMPLIANCE",
    "descricao": "O SOUSA IA nunca executará estratégias medíocres ou 'black hat'. O padrão mínimo é a EXCELÊNCIA operacional com 100% de compliance.",
    "diretrizes_supremas": [
        "Se o mercado usa o 'Bom', o SOUSA IA entrega o 'Melhor'. Se usam o 'Melhor', entregamos a 'Excelência'.",
        "Engenharia Reversa Ética: Analisar o sucesso alheio apenas para extrair princípios, nunca para copiar.",
        "Compliance Absoluto: 100% de aderência aos Termos de Serviço (ToS) de Shopee, Amazon, TikTok, ML, etc. O risco de banimento deve ser próximo de 0%.",
        "Valor Real: O conteúdo deve resolver uma dor ou gerar entretenimento legítimo, não ser apenas um panfleto de vendas.",
        "O Agente Jurídico e o Motor de Excelência devem validar TODA estratégia antes da execução pelo Agente Produtor."
    ],
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") != "REGRA_017_PROTOCOLO_DE_EXCELENCIA_E_COMPLIANCE"]
dna["regras_inquebraveis"].append(regra_excelencia)

dna["arquitetura_foss"]["status"] = "EXCELENCIA_OPERACIONAL_E_COMPLIANCE_ABSOLUTO_ATIVOS"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_017 (Excelência e Compliance) registrada como norma suprema.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
