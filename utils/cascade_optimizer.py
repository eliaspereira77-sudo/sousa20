"""
SOUSA 2.0 - Integração Cascata + Otimizador (utils/cascade_optimizer.py)
Função: Unir a inteligência da cascata com a otimização de tokens.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.api_cascade import API_CASCADE
from utils.token_optimizer import TOKEN_OPTIMIZER

class CascadeOptimizer:
    def __init__(self):
        self.cascade = API_CASCADE
        self.optimizer = TOKEN_OPTIMIZER

    def executar_tarefa_otimizada(self, tarefa, prompt_original):
        """
        Executa uma tarefa com otimização completa:
        1. Otimiza o prompt
        2. Seleciona nível ideal da cascata
        3. Executa com fallback automático
        4. Registra métricas de ROI
        """
        # 1. Otimiza prompt
        prompt_otimizado = self.optimizer.otimizar_prompt(prompt_original)
        
        # 2. Adiciona prioridade baseada no otimizador
        prioridade = self.optimizer.priorizar_tarefa(tarefa)
        tarefa["prioridade"] = prioridade["prioridade"]
        
        # 3. Executa cascata
        resultado_cascata = self.cascade.executar_cascata(tarefa)
        
        # 4. Calcula ROI
        tokens_estimados = prompt_otimizado["tokens_estimados"]
        valor_gerado = self._estimar_valor(tarefa, resultado_cascata)
        roi = self.optimizer.calcular_roi_tokens(tarefa, tokens_estimados, valor_gerado)
        
        return {
            "prompt_otimizado": prompt_otimizado,
            "resultado_cascata": resultado_cascata,
            "roi": roi,
            "mensagem": f"Tarefa executada com sucesso no nível {resultado_cascata.get('nivel_final', 'desconhecido')}"
        }

    def _estimar_valor(self, tarefa, resultado):
        """Estima o valor gerado pela tarefa."""
        # Lógica simplificada - em produção seria mais sofisticada
        if resultado.get("status") == "CONCLUIDO":
            nivel = resultado.get("nivel_final", "")
            if "FRELLMALPI" in nivel:
                return 1000  # Alto valor
            elif "OLLAMA" in nivel:
                return 500   # Valor médio
            elif "CACHE" in nivel:
                return 100   # Valor baixo (mas custo zero)
        return 0

CASCADE_OPTIMIZER = CascadeOptimizer()
