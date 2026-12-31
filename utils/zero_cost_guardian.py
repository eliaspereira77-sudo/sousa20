"""
SOUSA 2.0 - Guardião do Custo Zero (utils/zero_cost_guardian.py)
Função: Bloquear QUALQUER gasto até que o SOUSA 2.0 gere receita própria comprovada.
Princípio: 0800 ABSOLUTO. Nada de gastos. Soberania financeira antes de tudo.
"""
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("ZeroCostGuardian")

class ZeroCostGuardian:
    def __init__(self):
        self.status_financeiro_path = Path("data/status_financeiro.json")
        self.log_gastos_bloqueados_path = Path("data/gastos_bloqueados.json")
        self.receitas_path = Path("data/receitas_comprovadas.json")
        self.status = "BLOQUEIO_TOTAL_ATIVO"
        
        # Lista BRANCA de serviços gratuitos permitidos (0800)
        self.servicos_gratuitos_permitidos = [
            "ollama_local",
            "frellmalpi_local",
            "google_drive_5tb",
            "google_colab_free",
            "github_free",
            "huggingface_free",
            "groq_free_tier",
            "openrouter_free",
            "termux_android",
            "python_foss",
            "opencv_foss",
            "rclone_foss"
        ]
        
        logger.info("Guardião do Custo Zero inicializado. BLOQUEIO TOTAL ATIVO.")

    def validar_gasto(self, servico, valor_estimado, justificativa=""):
        """
        Valida se um gasto é permitido.
        Retorna: {"permitido": bool, "motivo": str, "alternativa_gratuita": str}
        """
        logger.info(f"Validando gasto: {servico} | R$ {valor_estimado}")
        
        # Verifica se há receita própria registrada
        status = self._carregar_status_financeiro()
        tem_receita = status.get("receita_propria_comprovada", False)
        
        # Se é serviço gratuito da lista branca, permite
        if servico.lower() in self.servicos_gratuitos_permitidos:
            return {
                "permitido": True,
                "motivo": "Serviço gratuito da lista branca (0800)",
                "alternativa_gratuita": None
            }
        
        # Se há receita própria comprovada, permite (com limites)
        if tem_receita:
            limite_mensal = status.get("limite_mensal_apos_receita", 50.00)
            gastos_mes = self._calcular_gastos_mes()
            
            if gastos_mes + valor_estimado <= limite_mensal:
                return {
                    "permitido": True,
                    "motivo": f"Receita própria comprovada. Dentro do limite mensal (R$ {limite_mensal})",
                    "alternativa_gratuita": None
                }
            else:
                return {
                    "permitido": False,
                    "motivo": f"Limite mensal excedido. Gastos do mês: R$ {gastos_mes:.2f} + R$ {valor_estimado:.2f} > R$ {limite_mensal:.2f}",
                    "alternativa_gratuita": self._sugerir_alternativa_gratuita(servico)
                }
        
        # BLOQUEIO TOTAL: sem receita própria, nada de gastos
        self._registrar_gasto_bloqueado(servico, valor_estimado, justificativa)
        
        return {
            "permitido": False,
            "motivo": "BLOQUEIO TOTAL: Sem receita própria comprovada. Regra 0800 absoluta.",
            "alternativa_gratuita": self._sugerir_alternativa_gratuita(servico)
        }

    def _sugerir_alternativa_gratuita(self, servico):
        """Sugere alternativa gratuita para o serviço pago."""
        mapa_alternativas = {
            "openai_api": "ollama_local ou huggingface_free",
            "anthropic_api": "ollama_local ou huggingface_free",
            "google_cloud_paid": "google_colab_free ou google_drive_5tb",
            "aws_paid": "google_colab_free",
            "azure_paid": "google_colab_free",
            "shutterstock": "unsplash_free ou pexels_free",
            "adobe_premium": "gimp_foss ou canva_free",
            "midjourney": "stable_diffusion_local",
            "chatgpt_plus": "ollama_local + frellmalpi",
            "copilot_pro": "vscode_free + ollama_local"
        }
        
        servico_lower = servico.lower()
        for chave, alternativa in mapa_alternativas.items():
            if chave in servico_lower:
                return alternativa
        
        return "Buscar alternativa FOSS via Agente Caçador de Skills (github_skill_hunter)"

    def registrar_receita_propria(self, valor, fonte, comprovante=""):
        """
        Registra receita própria comprovada (desbloqueia gastos limitados).
        """
        receitas = self._carregar_receitas()
        
        entrada = {
            "timestamp": datetime.now().isoformat(),
            "valor": valor,
            "fonte": fonte,
            "comprovante": comprovante,
            "status": "COMPROVADA"
        }
        
        receitas.append(entrada)
        self._salvar_receitas(receitas)
        
        # Atualiza status financeiro
        status = self._carregar_status_financeiro()
        status["receita_propria_comprovada"] = True
        status["total_receitas"] = sum(r["valor"] for r in receitas)
        status["data_primeira_receita"] = receitas[0]["timestamp"] if receitas else None
        status["limite_mensal_apos_receita"] = min(status["total_receitas"] * 0.1, 100.00)  # 10% da receita, máx R$100
        self._salvar_status_financeiro(status)
        
        logger.info(f"Receita própria registrada: R$ {valor} de {fonte}")
        
        return {
            "status": "RECEITA_REGISTRADA",
            "mensagem": f"Receita de R$ {valor} registrada. Limite mensal de gastos liberado: R$ {status['limite_mensal_apos_receita']:.2f}",
            "novo_status": status
        }

    def _calcular_gastos_mes(self):
        """Calcula gastos do mês atual."""
        log = self._carregar_gastos_bloqueados()
        mes_atual = datetime.now().strftime("%Y-%m")
        
        gastos_mes = [g for g in log if g["timestamp"].startswith(mes_atual)]
        return sum(g.get("valor_estimado", 0) for g in gastos_mes)

    def _registrar_gasto_bloqueado(self, servico, valor, justificativa):
        """Registra tentativa de gasto bloqueado."""
        log = self._carregar_gastos_bloqueados()
        
        entrada = {
            "timestamp": datetime.now().isoformat(),
            "servico": servico,
            "valor_estimado": valor,
            "justificativa": justificativa,
            "status": "BLOQUEADO_GUARDIAO"
        }
        
        log.append(entrada)
        
        # Mantém apenas últimos 100 registros
        if len(log) > 100:
            log = log[-100:]
        
        self._salvar_gastos_bloqueados(log)

    def _carregar_status_financeiro(self):
        try:
            if self.status_financeiro_path.exists():
                with open(self.status_financeiro_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return {"receita_propria_comprovada": False, "total_receitas": 0.0}

    def _salvar_status_financeiro(self, status):
        self.status_financeiro_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.status_financeiro_path, 'w', encoding='utf-8') as f:
            json.dump(status, f, indent=4, ensure_ascii=False)

    def _carregar_gastos_bloqueados(self):
        try:
            if self.log_gastos_bloqueados_path.exists():
                with open(self.log_gastos_bloqueados_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_gastos_bloqueados(self, log):
        self.log_gastos_bloqueados_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log_gastos_bloqueados_path, 'w', encoding='utf-8') as f:
            json.dump(log, f, indent=4, ensure_ascii=False)

    def _carregar_receitas(self):
        try:
            if self.receitas_path.exists():
                with open(self.receitas_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_receitas(self, receitas):
        self.receitas_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.receitas_path, 'w', encoding='utf-8') as f:
            json.dump(receitas, f, indent=4, ensure_ascii=False)

    def obter_status_financeiro(self):
        """Retorna status financeiro completo."""
        status = self._carregar_status_financeiro()
        gastos_bloqueados = self._carregar_gastos_bloqueados()
        receitas = self._carregar_receitas()
        
        return {
            "status_geral": "BLOQUEIO_TOTAL_ATIVO" if not status.get("receita_propria_comprovada") else "RECEITA_COMPROVADA_ATIVA",
            "receita_propria_comprovada": status.get("receita_propria_comprovada", False),
            "total_receitas": status.get("total_receitas", 0.0),
            "limite_mensal_gastos": status.get("limite_mensal_apos_receita", 0.0),
            "gastos_mes_atual": self._calcular_gastos_mes(),
            "tentativas_bloqueadas": len(gastos_bloqueados),
            "servicos_gratuitos_permitidos": len(self.servicos_gratuitos_permitidos)
        }

ZERO_COST_GUARDIAN = ZeroCostGuardian()
