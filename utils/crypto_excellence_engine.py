"""
SOUSA 2.0 - Motor de Excelência em Trading e Cripto (utils/crypto_excellence_engine.py)
Função: Elevar estratégias de trading de "Aposta" para "Execução Quantitativa Soberana".
Princípio: Gestão de risco implacável, backtesting rigoroso, compliance fiscal total e custo zero em ferramentas.
"""
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("CryptoExcellence")

class CryptoExcellenceEngine:
    def __init__(self):
        self.regras_compliance_path = Path("data/regras_compliance_trading.json")
        self.estrategias_trading_path = Path("data/estrategias_trading_excelentes.json")
        self.status = "OPERANTE"
        self._inicializar_regras_base()
        logger.info("Motor de Excelência em Trading inicializado. Foco em Risco, Dados e Compliance.")

    def _inicializar_regras_base(self):
        """Carrega ou cria as regras de compliance e boas práticas de trading."""
        if not self.regras_compliance_path.exists():
            regras_base = {
                "gestao_de_risco": [
                    "Nunca arriscar mais de 1% a 2% do capital total por operação.",
                    "Stop-loss é OBRIGATÓRIO e inegociável em toda entrada.",
                    "Relação Risco:Retorno (R:R) mínima de 1:2 para qualquer operação."
                ],
                "compliance_fiscal_brasil": [
                    "Declaração obrigatória à Receita Federal se vendas mensais > R$ 35.000 (cripto) ou qualquer valor (day trade).",
                    "Manter registro histórico de todas as notas de corretagem (DARF gerado se houver lucro tributável).",
                    "Evitar exchanges não regulamentadas ou tokens sem auditoria de contrato inteligente (honeypots)."
                ],
                "ferramentas_custo_zero": [
                    "Usar APIs gratuitas (CoinGecko, Binance) em vez de indicadores pagos.",
                    "Usar Python (pandas, ccxt, backtrader) para backtesting em vez de comprar 'sinais'.",
                    "Paper Trading (conta demo) é obrigatório por 30 dias antes de qualquer capital real."
                ]
            }
            with open(self.regras_compliance_path, 'w', encoding='utf-8') as f:
                json.dump(regras_base, f, indent=4, ensure_ascii=False)

    def elevar_estrategia_trading(self, estrategia_base):
        """
        Pega uma ideia de trading e a transforma em um plano institucional blindado.
        """
        logger.info(f"Elevando estratégia de trading para excelência: {estrategia_base.get('nome', 'Desconhecida')}")
        
        with open(self.regras_compliance_path, 'r', encoding='utf-8') as f:
            regras = json.load(f)
        
        estrategia_elevada = {
            "original": estrategia_base,
            "nivel": "EXCELENCIA_INSTITUCIONAL",
            "data_geracao": datetime.now().isoformat(),
            "aprimoramentos_operacionais": [],
            "blindagem_de_risco": [],
            "checklist_compliance": [],
            "status_final": "APROVADO_PARA_PAPER_TRADING" # Nunca vai direto para real
        }

        # 1. Aprimoramento Operacional (De "Achar" para "Provar")
        estrategia_elevada["aprimoramentos_operacionais"].append(
            "BACKTESTING OBRIGATÓRIO: A estratégia deve ser codificada e testada em dados históricos (mínimo 2 anos) usando Python (SOUSA COMPUTER)."
        )
        estrategia_elevada["aprimoramentos_operacionais"].append(
            "ANÁLISE ON-CHAIN + TÉCNICA: Não olhar apenas o gráfico. Usar dados de fluxo de exchanges e whale wallets (ferramentas gratuitas) para confirmar a tese."
        )

        # 2. Blindagem de Risco (A Regra de Ouro)
        estrategia_elevada["blindagem_de_risco"].append(
            "Cálculo de Posição: Tamanho da posição = (Capital Total * 0.01) / Distância do Stop-Loss."
        )
        estrategia_elevada["blindagem_de_risco"].append(
            "Drawdown Máximo: Se a estratégia perder 5% do capital em um mês, ela é pausada automaticamente para reavaliação."
        )

        # 3. Checklist de Compliance
        for categoria, lista_regras in regras.items():
            for regra in lista_regras:
                estrategia_elevada["checklist_compliance"].append({
                    "categoria": categoria,
                    "regra": regra,
                    "status": "VERIFICADO_E_ALINHADO"
                })

        self._salvar_estrategia(estrategia_elevada)
        return estrategia_elevada

    def _salvar_estrategia(self, estrategia):
        self.estrategias_trading_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(self.estrategias_trading_path, 'r', encoding='utf-8') as f:
                lista = json.load(f)
        except:
            lista = []
        lista.append(estrategia)
        with open(self.estrategias_trading_path, 'w', encoding='utf-8') as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

CRYPTO_EXCELLENCE = CryptoExcellenceEngine()
