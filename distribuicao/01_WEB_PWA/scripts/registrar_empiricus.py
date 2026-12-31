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

regra_empiricus = {
    "id": "REGRA_019_PADRAO_DE_EXCELENCIA_EMPIRICUS",
    "descricao": "Toda estratégia financeira ou de negócio deve passar pelo crivo do Padrão Empiricus: Dados > Hype, Macro > Micro, Proteção > Especulação.",
    "pilares_inegociaveis": [
        "1. DADOS EMPÍRICOS: Nenhuma decisão é tomada sem backtesting, histórico ou análise estatística robusta.",
        "2. ANÁLISE MACRO: O contexto econômico global e local deve favorecer a tese, não ignorá-la.",
        "3. ASSIMETRIA FAVORÁVEL: O potencial de ganho deve ser, no mínimo, 3x superior ao risco assumido.",
        "4. VIÉS CONTRARIAN: Fugir do consenso eufórico. Comprar o medo, vender a ganância.",
        "5. TRANSPARÊNCIA BRUTAL: O sistema deve apontar os riscos reais, sem sugar-coating ou otimismo infundado."
    ],
    "acao_obrigatoria": "O Motor Empiricus (utils/empiricus_excellence_engine.py) deve ser consultado ANTES de qualquer alocação de capital ou lançamento de campanha pela Tríade Financeira.",
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") != "REGRA_019_PADRAO_DE_EXCELENCIA_EMPIRICUS"]
dna["regras_inquebraveis"].append(regra_empiricus)

dna["arquitetura_foss"]["status"] = "PADRAO_EMPIRICUS_ATIVO_E_HEGEMONICO"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_019 (Padrão Empiricus) registrada como lei suprema do ecossistema.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
