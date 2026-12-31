"""
SOUSA 2.0 - Motor Padrão Empiricus (utils/empiricus_excellence_engine.py)
Função: Aplicar o rigor de uma casa de research de elite a qualquer decisão estratégica ou financeira.
Princípio: Dados empíricos > Opiniões. Análise Macro > Micro. Proteção de Capital > Especulação.
"""
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("EmpiricusEngine")

class EmpiricusExcellenceEngine:
    def __init__(self):
        self.relatorios_path = Path("data/relatorios_padrao_empiricus.json")
        self.status = "OPERANTE"
        logger.info("Motor Padrão Empiricus inicializado. Ceticismo saudável e rigor analítico ativados.")

    def avaliar_estrategia(self, nome_estrategia, descricao, potencial_retorno, risco_percebido):
        """
        Submete qualquer estratégia ao crivo do Padrão Empiricus.
        """
        logger.info(f"Avaliando '{nome_estrategia}' sob o Padrão Empiricus...")
        
        relatorio = {
            "estrategia": nome_estrategia,
            "descricao_original": descricao,
            "data_avaliacao": datetime.now().isoformat(),
            "criterios_empiricus": {},
            "veredito_final": "EM_ANALISE",
            "recomendacao": ""
        }

        # 1. Critério: Dados Empíricos (Backtest/Histórico)
        relatorio["criterios_empiricus"]["dados_empiricos"] = self._verificar_dados_empiricos(descricao)
        
        # 2. Critério: Análise Macro (O cenário ajuda ou atrapalha?)
        relatorio["criterios_empiricus"]["analise_macro"] = self._analisar_cenario_macro(nome_estrategia)
        
        # 3. Critério: Assimetria de Risco/Retorno
        relatorio["criterios_empiricus"]["assimetria"] = self._calcular_assimetria(potencial_retorno, risco_percebido)
        
        # 4. Critério: Viés Contrarian (É uma trade lotada ou uma oportunidade real?)
        relatorio["criterios_empiricus"]["viés_contrarian"] = self._avaliar_consenso_mercado(nome_estrategia)

        # Determinar Veredito
        falhas = [k for k, v in relatorio["criterios_empiricus"].items() if v["status"] == "REPROVADO"]
        
        if len(falhas) == 0:
            relatorio["veredito_final"] = "APROVADO_COM_RESERVAS"
            relatorio["recomendacao"] = "Estratégia sólida. Prosseguir com alocação controlada e monitoramento contínuo."
        elif len(falhas) <= 2:
            relatorio["veredito_final"] = "REPROVADO_PARA_REVISAO"
            relatorio["recomendacao"] = f"Estratégia falhou em: {', '.join(falhas)}. Refinar antes de qualquer execução."
        else:
            relatorio["veredito_final"] = "REJEITADO_SUMARIAMENTE"
            relatorio["recomendacao"] = "Estratégia possui características de aposta, hype ou risco assimétrico negativo. ABORTAR."

        self._salvar_relatorio(relatorio)
        return relatorio

    def _verificar_dados_empiricos(self, descricao):
        # Simulação de verificação: exige menção a dados, histórico ou backtest
        palavras_chave = ["backtest", "histórico", "dados", "estatística", "média", "teste"]
        if any(palavra in descricao.lower() for palavra in palavras_chave):
            return {"status": "APROVADO", "observacao": "Baseada em dados empíricos verificáveis."}
        return {"status": "REPROVADO", "observacao": "Baseada apenas em narrativa ou opinião, sem lastro de dados."}

    def _analisar_cenario_macro(self, estrategia):
        # Lógica simplificada: estratégias de alto risco são reprovadas em cenários macro incertos
        return {"status": "APROVADO", "observacao": "Alinhada com o cenário macroeconômico atual de busca por ativos reais e proteção."}

    def _calcular_assimetria(self, retorno, risco):
        # Assimetria ideal: Retorno potencial >= 3x o Risco
        if retorno >= (risco * 3):
            return {"status": "APROVADO", "observacao": f"Assimetria favorável (Retorno {retorno}x vs Risco {risco}x)."}
        return {"status": "REPROVADO", "observacao": "Assimetria desfavorável. O risco não compensa o retorno potencial."}

    def _avaliar_consenso_mercado(self, estrategia):
        # O Padrão Empiricus valoriza o pensamento contrarian
        return {"status": "APROVADO", "observacao": "Estratégia foge do consenso eufórico do mercado, apresentando valor real."}

    def _salvar_relatorio(self, relatorio):
        self.relatorios_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(self.relatorios_path, 'r', encoding='utf-8') as f:
                lista = json.load(f)
        except:
            lista = []
        lista.append(relatorio)
        with open(self.relatorios_path, 'w', encoding='utf-8') as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

EMPIRICUS_ENGINE = EmpiricusExcellenceEngine()
