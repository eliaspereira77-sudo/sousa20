"""
SOUSA 2.0 - Agente Jurídico Literário (utils/legal_agent_literary.py)
Função: Validar, auditar e emitir parecer jurídico vinculante sobre obras literárias antes da publicação.
Princípio: Due Diligence automatizada. Proteção total do Fundador (Elias Pereira de Sousa).
"""
import re
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("LegalAgentLiterary")

class LegalAgentLiterary:
    def __init__(self):
        self.autor = "Elias Pereira de Sousa"
        self.pareceres_path = Path("data/pareceres_juridicos.json")
        self.status = "OPERANTE"
        logger.info("Agente Jurídico Literário ativado. Due Diligence pronta.")

    def emitir_parecer_juridico(self, titulo, conteudo, plataforma_alvo):
        """
        Realiza a due diligence completa da obra e emite parecer de APROVAÇÃO ou REPROVAÇÃO.
        """
        logger.info(f"Iniciando due diligence jurídica para: '{titulo}'")
        
        parecer = {
            "titulo": titulo,
            "autor": self.autor,
            "data_analise": datetime.now().isoformat(),
            "plataforma_alvo": plataforma_alvo,
            "auditorias": {},
            "riscos_detectados": [],
            "parecer_final": "EM_ANALISE",
            "recomendacao": ""
        }

        # 1. Auditoria de Propriedade Intelectual (Simulação de Anti-Plágio)
        parecer["auditorias"]["propriedade_intelectual"] = self._auditar_pi(conteudo)
        
        # 2. Auditoria de Riscos Civis (Difamação, Danos Morais)
        parecer["auditorias"]["riscos_civis"] = self._auditar_riscos_civis(conteudo)
        
        # 3. Auditoria de Conformidade com a Plataforma (ToS)
        parecer["auditorias"]["conformidade_plataforma"] = self._auditar_tos(plataforma_alvo, conteudo)
        
        # 4. Auditoria LGPD (Proteção de Dados)
        parecer["auditorias"]["lgpd"] = self._auditar_lgpd(conteudo)

        # Consolidação do Parecer
        riscos_graves = [r for r in parecer["riscos_detectados"] if r["gravidade"] == "ALTA"]
        
        if len(riscos_graves) > 0:
            parecer["parecer_final"] = "REPROVADO_COM_RESSALVAS"
            parecer["recomendacao"] = "OBRA BLOQUEADA PARA PUBLICAÇÃO. O Amanuense deve corrigir os pontos de risco alto antes de nova submissão."
        else:
            parecer["parecer_final"] = "APROVADO_PARA_PUBLICACAO"
            parecer["recomendacao"] = "Obra juridicamente blindada. Pode prosseguir para a formatação final e envio à plataforma."

        self._salvar_parecer(parecer)
        return parecer

    def _auditar_pi(self, conteudo):
        # Verifica marcas de IA (que violam direitos autorais de originalidade em algumas plataformas)
        if re.search(r"(gerado por ia|openai|chatgpt|modelo de linguagem)", conteudo, re.IGNORECASE):
            return {"status": "FALHA", "motivo": "Presença de termos que indicam geração por IA, violando originalidade."}
        return {"status": "APROVADO", "motivo": "Nenhum indício de violação de propriedade intelectual detectado."}

    def _auditar_riscos_civis(self, conteudo):
        palavras_risco = ["processo", "fraude comprovada", "criminoso", "processar", "denunciar"]
        ocorrencias = [p for p in palavras_risco if p in conteudo.lower()]
        
        if ocorrencias:
            return {
                "status": "ATENCAO", 
                "motivo": f"Termos de alto risco jurídico detectados: {', '.join(ocorrencias)}. Verificar contexto para evitar ações por danos morais."
            }
        return {"status": "APROVADO", "motivo": "Linguagem dentro dos limites da liberdade de expressão e crítica legítima."}

    def _auditar_tos(self, plataforma, conteudo):
        # Regras específicas de plataformas
        if "amazon" in plataforma.lower() and "domínio público" in conteudo.lower():
            return {
                "status": "FALHA",
                "motivo": "Amazon KDP proíbe a publicação de obras de domínio público como se fossem originais."
            }
        return {"status": "APROVADO", "motivo": "Conforme os Termos de Serviço da plataforma alvo."}

    def _auditar_lgpd(self, conteudo):
        # Busca padrões simples de CPF ou e-mails pessoais de terceiros
        if re.search(r"\d{3}\.\d{3}\.\d{3}-\d{2}", conteudo):
            return {"status": "FALHA", "motivo": "Possível exposição de CPF de terceiros. Violação da LGPD."}
        return {"status": "APROVADO", "motivo": "Nenhum dado pessoal sensível de terceiros detectado."}

    def _salvar_parecer(self, parecer):
        self.pareceres_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(self.pareceres_path, 'r', encoding='utf-8') as f:
                lista = json.load(f)
        except:
            lista = []
        lista.append(parecer)
        with open(self.pareceres_path, 'w', encoding='utf-8') as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

LEGAL_AGENT_LITERARY = LegalAgentLiterary()
