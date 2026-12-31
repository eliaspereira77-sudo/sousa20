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

regra_compliance = {
    "id": "REGRA_023_CONFORMIDADE_LEGAL_E_NORMATIVA_LITERARIA",
    "descricao": "Toda obra literária do SOUSA 2.0 deve estar 100% em conformidade com as leis de direitos autorais e normas literárias nacionais e internacionais.",
    "diretrizes_supremas": [
        "Proteção total pela Lei de Direitos Autorais (Lei 9.610/98 - Brasil) e tratados internacionais (Convenção de Berna).",
        "Geração automática de Página de Créditos com Ficha Catalográfica (CIP) e Aviso Legal.",
        "Aderência estrita às normas ABNT (NBR 6023, 10520) e Chicago Manual of Style para citações e referências.",
        "Formatação de saída compatível com padrões EPUB 3.0, PDF/A e MOBI.",
        "Verificação obrigatória de originalidade e integridade de citações antes da publicação.",
        "Autoria exclusiva e inalienável de Elias Pereira de Sousa."
    ],
    "acao_obrigatoria": "O Motor de Conformidade (utils/literary_compliance.py) deve processar a obra FINAL do Amanuense ANTES de qualquer envio às plataformas de publicação.",
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") != "REGRA_023_CONFORMIDADE_LEGAL_E_NORMATIVA_LITERARIA"]
dna["regras_inquebraveis"].append(regra_compliance)

dna["arquitetura_foss"]["status"] = "CONFORMIDADE_LEGAL_E_NORMATIVA_100_PERCENTO_ATIVA"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_023 (Conformidade Legal e Normativa) registrada como lei suprema.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
