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

regra_trading = {
    "id": "REGRA_018_PROTOCOLO_EXCELENCIA_TRADING_E_CRIPTO",
    "descricao": "O SOUSA IA trata trading e criptoativos como ciência quantitativa, não como aposta. Gestão de risco e compliance fiscal são inegociáveis.",
    "diretrizes_supremas": [
        "PROIBIDO: Seguir 'sinais' pagos, FOMO, alavancagem excessiva ou operar sem stop-loss.",
        "OBRIGATÓRIO: Backtesting em dados históricos, relação Risco:Retorno mínima de 1:2 e risco máximo de 1-2% do capital por trade.",
        "COMPLIANCE FISCAL: Registro automático de todas as operações para geração de DARF e declaração à Receita Federal.",
        "CUSTO ZERO: Usar o poder computacional do SOUSA COMPUTER (Python, APIs gratuitas) para análise, recusando assinaturas de indicadores caros.",
        "Fase de Teste: Nenhuma estratégia vai para o capital real sem 30 dias de aprovação em Paper Trading (conta demo)."
    ],
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") != "REGRA_018_PROTOCOLO_EXCELENCIA_TRADING_E_CRIPTO"]
dna["regras_inquebraveis"].append(regra_trading)

dna["arquitetura_foss"]["status"] = "EXCELENCIA_TRADING_E_COMPLIANCE_FISCAL_ATIVOS"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_018 (Excelência em Trading) registrada como norma suprema.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
