"""
SOUSA 2.0 - Gatekeeper Jurídico Universal (utils/legal_gatekeeper_universal.py)
Função: Validar e blindar TODA e QUALQUER produção do SOUSA 2.0 antes de ir para o mundo externo.
Princípio: NADA sai do ecossistema sem o Parecer Jurídico Vinculante. Zero exceções.
Tipos cobertos: Livros, vídeos, posts, anúncios, estratégias de trading, afiliados, código, etc.
"""
import re
import json
import hashlib
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("LegalGatekeeperUniversal")

class LegalGatekeeperUniversal:
    def __init__(self):
        self.autor = "Elias Pereira de Sousa"
        self.pareceres_path = Path("data/pareceres_juridicos_universais.json")
        self.status = "GATEKEEPER_UNIVERSAL_ATIVO"
        logger.info("Gatekeeper Jurídico Universal ativado. TODA produção será validada.")

    def validar_producao(self, tipo_producao, titulo, conteudo, plataforma_destino="interna"):
        """
        Valida QUALQUER tipo de produção do SOUSA 2.0.
        tipo_producao: livro, video, post, anuncio, estrategia_trading, afiliados, codigo, outro
        """
        logger.info(f"Validando produção: [{tipo_producao}] '{titulo}' -> {plataforma_destino}")

        parecer = {
            "id": self._gerar_hash_parecer(titulo, conteudo),
            "tipo_producao": tipo_producao,
            "titulo": titulo,
            "autor": self.autor,
            "plataforma_destino": plataforma_destino,
            "data_analise": datetime.now().isoformat(),
            "auditorias": {},
            "riscos_detectados": [],
            "parecer_final": "EM_ANALISE",
            "recomendacao": "",
            "hash_aprovacao": None
        }

        # ══════════════════════════════════════════════════════════════
        # AUDITORIA 1: PROPRIEDADE INTELECTUAL (TODOS OS TIPOS)
        # ══════════════════════════════════════════════════════════════
        parecer["auditorias"]["propriedade_intelectual"] = self._auditar_pi(conteudo)

        # ══════════════════════════════════════════════════════════════
        # AUDITORIA 2: RISCOS CIVIS E PENAIS (TODOS OS TIPOS)
        # ══════════════════════════════════════════════════════════════
        parecer["auditorias"]["riscos_civis"] = self._auditar_riscos_civis(conteudo)

        # ══════════════════════════════════════════════════════════════
        # AUDITORIA 3: LGPD E DADOS PESSOAIS (TODOS OS TIPOS)
        # ══════════════════════════════════════════════════════════════
        parecer["auditorias"]["lgpd"] = self._auditar_lgpd(conteudo)

        # ══════════════════════════════════════════════════════════════
        # AUDITORIA 4: CONFORMIDADE COM A PLATAFORMA (ToS)
        # ══════════════════════════════════════════════════════════════
        parecer["auditorias"]["conformidade_plataforma"] = self._auditar_tos(plataforma_destino, conteudo, tipo_producao)

        # ══════════════════════════════════════════════════════════════
        # AUDITORIA 5: ESPECÍFICA POR TIPO DE PRODUÇÃO
        # ══════════════════════════════════════════════════════════════
        parecer["auditorias"]["especifica"] = self._auditar_especifica(tipo_producao, conteudo)

        # ══════════════════════════════════════════════════════════════
        # CONSOLIDAÇÃO DO PARECER
        # ══════════════════════════════════════════════════════════════
        riscos_altos = [r for r in parecer["riscos_detectados"] if r.get("gravidade") == "ALTA"]

        if len(riscos_altos) > 0:
            parecer["parecer_final"] = "REPROVADO"
            parecer["recomendacao"] = f"PRODUÇÃO BLOQUEADA. {len(riscos_altos)} risco(s) grave(s) detectado(s). Corrigir e reenviar."
            parecer["hash_aprovacao"] = None
        else:
            parecer["parecer_final"] = "APROVADO"
            parecer["recomendacao"] = "Produção juridicamente blindada. Autorizada para publicação/execução."
            parecer["hash_aprovacao"] = parecer["id"]

        self._salvar_parecer(parecer)
        logger.info(f"Parecer emitido: {parecer['parecer_final']} para '{titulo}'")
        return parecer

    def verificar_hash_aprovacao(self, hash_parecer):
        """
        O Orquestrador chama este método antes de qualquer ação externa.
        Se o hash não existir ou não for APROVADO, a ação é BLOQUEADA.
        """
        pareceres = self._carregar_pareceres()
        for p in pareceres:
            if p.get("hash_aprovacao") == hash_parecer and p["parecer_final"] == "APROVADO":
                return {"autorizado": True, "mensagem": "Hash de aprovação jurídica válido."}
        return {"autorizado": False, "mensagem": "Hash inválido ou produção não aprovada. AÇÃO BLOQUEADA pelo Gatekeeper Jurídico."}

    # ══════════════════════════════════════════════════════════════════
    # AUDITORIAS INTERNAS
    # ══════════════════════════════════════════════════════════════════

    def _auditar_pi(self, conteudo):
        termos_proibidos = [
            r"gerado por ia", r"openai", r"chatgpt", r"modelo de linguagem",
            r"como assistente virtual", r"fui treinado", r"segundo minha programação"
        ]
        for termo in termos_proibidos:
            if re.search(termo, conteudo, re.IGNORECASE):
                self._adicionar_risco("ALTA", f"Termo de IA detectado: '{termo}'. Viola originalidade.")
                return {"status": "REPROVADO", "motivo": "Presença de termos que indicam geração por IA."}
        return {"status": "APROVADO", "motivo": "Sem indícios de violação de PI."}

    def _auditar_riscos_civis(self, conteudo):
        termos_risco = [
            (r"fraude\s+comprovada", "Acusação de fraude sem prova judicial"),
            (r"\bcriminoso\b", "Qualificação criminal de pessoa"),
            (r"\bprocessar\b.*\bpor\b", "Ameaça explícita de processo"),
            (r"\bdenunciar\b.*\bpolícia\b", "Referência a denúncia criminal"),
            (r"garantia\s+de\s+lucro", "Promessa de lucro (viola CDC e CVM)"),
            (r"retorno\s+garantido", "Promessa de retorno financeiro"),
            (r"risco\s+zero", "Promessa de risco zero (viola normas CVM)")
        ]
        for padrao, motivo in termos_risco:
            if re.search(padrao, conteudo, re.IGNORECASE):
                self._adicionar_risco("ALTA", f"Risco civil/penal: {motivo}")
                return {"status": "ATENCAO", "motivo": motivo}
        return {"status": "APROVADO", "motivo": "Linguagem dentro dos limites legais."}

    def _auditar_lgpd(self, conteudo):
        if re.search(r"\d{3}\.\d{3}\.\d{3}-\d{2}", conteudo):
            self._adicionar_risco("ALTA", "CPF exposto no conteúdo. Violação LGPD.")
            return {"status": "REPROVADO", "motivo": "CPF de terceiros exposto."}
        if re.search(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", conteudo):
            return {"status": "ATENCAO", "motivo": "E-mail detectado. Verificar se é do autor ou de terceiro."}
        return {"status": "APROVADO", "motivo": "Sem dados pessoais sensíveis de terceiros."}

    def _auditar_tos(self, plataforma, conteudo, tipo):
        regras = {
            "amazon": [
                (r"domínio\s+público", "Amazon proíbe publicar domínio público como original"),
                (r"compre\s+agora.*link", "Amazon proíbe links externos de afiliado dentro do Kindle")
            ],
            "tiktok": [
                (r"clique\s+no\s+link\s+agora", "TikTok penaliza redirecionamento agressivo"),
                (r"siga\s+e\s+curta", "TikTok penaliza engajamento artificial")
            ],
            "shopee": [
                (r"preço\s+errado", "Shopee penaliza informações enganosas de preço"),
                (r"frete\s+grátis\s+sempre", "Promessa de frete grátis sem base real")
            ],
            "youtube": [
                (r"inscreva-se\s+ou\s+será", "YouTube penaliza coerção de inscrição"),
                (r"conteúdo\s+copiado", "YouTube aplica strike por conteúdo reutilizado")
            ]
        }

        plataforma_lower = plataforma.lower()
        for chave, lista_regras in regras.items():
            if chave in plataforma_lower:
                for padrao, motivo in lista_regras:
                    if re.search(padrao, conteudo, re.IGNORECASE):
                        self._adicionar_risco("MEDIA", f"ToS {plataforma}: {motivo}")
                        return {"status": "ATENCAO", "motivo": motivo}

        return {"status": "APROVADO", "motivo": f"Conforme ToS de {plataforma}."}

    def _auditar_especifica(self, tipo, conteudo):
        if tipo == "estrategia_trading":
            if not re.search(r"(stop.?loss|gestão\s+de\s+risco|backtest)", conteudo, re.IGNORECASE):
                self._adicionar_risco("ALTA", "Estratégia de trading sem menção a stop-loss ou gestão de risco. Viola normas CVM.")
                return {"status": "REPROVADO", "motivo": "Trading sem gestão de risco explícita."}
            return {"status": "APROVADO", "motivo": "Estratégia inclui menção a gestão de risco."}

        elif tipo == "afiliados":
            if not re.search(r"(afiliado|parceria|divulgação|publicidade)", conteudo, re.IGNORECASE):
                self._adicionar_risco("MEDIA", "Conteúdo de afiliado sem disclaimer de divulgação. Viola CDC e CONAR.")
                return {"status": "ATENCAO", "motivo": "Falta disclaimer de afiliado."}
            return {"status": "APROVADO", "motivo": "Disclaimer de afiliado presente."}

        elif tipo == "video":
            if re.search(r"(conteúdo\s+adulto|violência\s+explícita)", conteudo, re.IGNORECASE):
                self._adicionar_risco("ALTA", "Conteúdo de vídeo com material proibido.")
                return {"status": "REPROVADO", "motivo": "Material proibido em plataformas."}
            return {"status": "APROVADO", "motivo": "Conteúdo de vídeo dentro das normas."}

        return {"status": "APROVADO", "motivo": "Sem auditorias específicas para este tipo."}

    def _adicionar_risco(self, gravidade, descricao):
        # Riscos são armazenados temporariamente e adicionados ao parecer atual
        if not hasattr(self, '_riscos_temp'):
            self._riscos_temp = []
        self._riscos_temp.append({"gravidade": gravidade, "descricao": descricao})

    def _gerar_hash_parecer(self, titulo, conteudo):
        texto = f"{titulo}{conteudo}{datetime.now().isoformat()}"
        return hashlib.sha256(texto.encode('utf-8')).hexdigest()[:16]

    def _salvar_parecer(self, parecer):
        self.pareceres_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(self.pareceres_path, 'r', encoding='utf-8') as f:
                lista = json.load(f)
        except:
            lista = []
        lista.append(parecer)
        if len(lista) > 200:
            lista = lista[-200:]
        with open(self.pareceres_path, 'w', encoding='utf-8') as f:
            json.dump(lista, f, indent=4, ensure_ascii=False)

    def _carregar_pareceres(self):
        try:
            if self.pareceres_path.exists():
                with open(self.pareceres_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

LEGAL_GATEKEEPER = LegalGatekeeperUniversal()
