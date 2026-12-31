"""
SOUSA 2.0 - Sistema Unificado de Cascatas (utils/cascade_unified.py)
Função: Gerenciar todas as cascatas do ecossistema em um único ponto de controle.
Princípio: Visão holística, roteamento inteligente, métricas unificadas.

Duas Cascatas Principais:
  1. CASCATA DE APIs: Para tarefas de IA (Ollama, Frellmalpi, cache)
  2. CASCATA DE MARKETPLACES: Para produção de conteúdo comercial
"""
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("CascadeUnified")

class CascadeUnified:
    def __init__(self):
        self.cofre_path = Path("SOUSA_COFRE_CHAVES.json")
        self.dna_path = Path("SOUSA_MEMORIA_DNA.json")
        self.metricas_path = Path("data/cascade_unified_metrics.json")
        self.status = "OPERANTE"
        
        # ══════════════════════════════════════════════════════════════════
        # CASCATA 1: APIs (IA e Processamento)
        # ══════════════════════════════════════════════════════════════════
        self.cascata_apis = {
            "nome": "CASCATA_DE_APIS",
            "descricao": "Hierarquia de recursos de IA para processamento inteligente",
            "niveis": [
                {
                    "id": "CACHE_LOCAL",
                    "nome": "Cache Local",
                    "custo": 0,
                    "velocidade": "INSTANTANEO",
                    "capacidade": "LIMITADA",
                    "uso": "Consultas repetidas, respostas cacheadas"
                },
                {
                    "id": "OLLAMA_LOCAL_PEQUENO",
                    "nome": "Ollama Local (Modelo Pequeno)",
                    "custo": 0,
                    "velocidade": "RAPIDO",
                    "capacidade": "TAREFAS_SIMPLES",
                    "modelos": ["llama3.2:1b", "phi3:mini", "tinyllama"],
                    "uso": "Tarefas simples no desktop local"
                },
                {
                    "id": "OLLAMA_SOUSA_COMPUTER",
                    "nome": "Ollama SOUSA COMPUTER (Modelo Médio)",
                    "custo": 0,
                    "velocidade": "MEDIO",
                    "capacidade": "TAREFAS_MEDIAS",
                    "modelos": ["llama3.1:8b", "mistral:7b", "gemma2:9b"],
                    "uso": "Tarefas médias na nuvem GCP"
                },
                {
                    "id": "FRELLMALPI",
                    "nome": "FRELLMALPI (Bilhões de Tokens)",
                    "custo": "ALTO",
                    "velocidade": "LENTO",
                    "capacidade": "TAREFAS_COMPLEXAS",
                    "uso": "Máximo poder para tarefas complexas"
                },
                {
                    "id": "APIS_GRATUITAS_EXTERNAS",
                    "nome": "APIs Gratuitas Externas",
                    "custo": 0,
                    "velocidade": "VARIADO",
                    "capacidade": "FALLBACK",
                    "provedores": ["Hugging Face", "Groq Free Tier", "OpenRouter Free"],
                    "uso": "APIs gratuitas como último recurso"
                },
                {
                    "id": "FALLBACK_GRACIOSO",
                    "nome": "Fallback Gracioso",
                    "custo": 0,
                    "velocidade": "IMEDIATO",
                    "capacidade": "NOTIFICACAO",
                    "uso": "Adiar tarefa ou notificar Fundador"
                }
            ]
        }
        
        # ══════════════════════════════════════════════════════════════════
        # CASCATA 2: MARKETPLACES (Produção Comercial)
        # ══════════════════════════════════════════════════════════════════
        self.cascata_marketplaces = {
            "nome": "CASCATA_DE_MARKETPLACES",
            "descricao": "Hierarquia de plataformas para produção de conteúdo comercial",
            "niveis": [
                {
                    "id": "SHOPEE",
                    "nome": "Shopee",
                    "custo": 0,
                    "alcance": "BRASIL_SUDESTE",
                    "publico": "Jovem, preço competitivo, frete grátis",
                    "uso": "Produtos de baixo/médio valor, promoções relâmpago"
                },
                {
                    "id": "MERCADO_LIVRE",
                    "nome": "Mercado Livre",
                    "custo": 0,
                    "alcance": "AMERICA_LATINA",
                    "publico": "Amplo, confiança, entrega rápida",
                    "uso": "Produtos variados, fullfillment, Mercado Pago"
                },
                {
                    "id": "AMAZON",
                    "nome": "Amazon",
                    "custo": 0,
                    "alcance": "GLOBAL",
                    "publico": "Premium, confiança, Prime",
                    "uso": "Produtos de alto valor, FBA, assinatura"
                },
                {
                    "id": "TIKTOK_SHOP",
                    "nome": "TikTok Shop",
                    "custo": 0,
                    "alcance": "GLOBAL_VIRAL",
                    "publico": "Gen Z, viral, vídeo curto",
                    "uso": "Produtos visuais, demonstração em vídeo, trends"
                },
                {
                    "id": "EBAY",
                    "nome": "eBay",
                    "custo": 0,
                    "alcance": "GLOBAL",
                    "publico": "Colecionadores, usados, leilão",
                    "uso": "Itens raros, usados, leilão, colecionáveis"
                },
                {
                    "id": "ALIEXPRESS",
                    "nome": "AliExpress",
                    "custo": 0,
                    "alcance": "GLOBAL_CHINA",
                    "publico": "Preço baixo, variedade, dropshipping",
                    "uso": "Produtos da China, dropshipping, atacado"
                },
                {
                    "id": "CUSTOM_MARKETPLACE",
                    "nome": "Marketplace Customizado",
                    "custo": "VARIADO",
                    "alcance": "NICHO_ESPECIFICO",
                    "publico": "Segmentado, fidelizado",
                    "uso": "Nichos específicos, produtos exclusivos"
                }
            ]
        }
        
        logger.info("CascadeUnified inicializado. 2 cascatas ativas: APIs + Marketplaces.")

    def selecionar_cascata(self, tarefa):
        """
        Seleciona qual cascata usar baseado no tipo de tarefa.
        """
        tipo = tarefa.get("tipo", "").lower()
        
        # Tarefas de IA/processamento -> Cascata de APIs
        if any(p in tipo for p in ["análise", "gerar", "criar", "processar", "roteiro", "texto", "ia"]):
            return self.cascata_apis
        
        # Tarefas comerciais/vendas -> Cascata de Marketplaces
        if any(p in tipo for p in ["venda", "anúncio", "marketplace", "produto", "shopee", "mercado"]):
            return self.cascata_marketplaces
        
        # Default: Cascata de APIs
        return self.cascata_apis

    def selecionar_nivel_api(self, tarefa):
        """
        Seleciona o nível ideal da Cascata de APIs.
        """
        complexidade = tarefa.get("complexidade", "media").lower()
        urgencia = tarefa.get("urgencia", "media").lower()
        
        if complexidade == "simples" and urgencia == "alta":
            return self.cascata_apis["niveis"][1]  # OLLAMA_LOCAL_PEQUENO
        elif complexidade == "simples":
            return self.cascata_apis["niveis"][0]  # CACHE_LOCAL
        elif complexidade == "complexa" and urgencia == "alta":
            return self.cascata_apis["niveis"][3]  # FRELLMALPI
        elif complexidade == "complexa":
            return self.cascata_apis["niveis"][2]  # OLLAMA_SOUSA_COMPUTER
        else:
            return self.cascata_apis["niveis"][1]  # OLLAMA_LOCAL_PEQUENO

    def selecionar_nivel_marketplace(self, tarefa):
        """
        Seleciona o nível ideal da Cascata de Marketplaces.
        """
        produto = tarefa.get("produto", {})
        valor = produto.get("valor", 0)
        publico = produto.get("publico", "geral").lower()
        
        # Produto de alto valor + público premium -> Amazon
        if valor > 500 and "premium" in publico:
            return self.cascata_marketplaces["niveis"][2]  # AMAZON
        
        # Produto visual + público jovem -> TikTok Shop
        if "jovem" in publico or "gen z" in publico:
            return self.cascata_marketplaces["niveis"][3]  # TIKTOK_SHOP
        
        # Produto raro/colecionável -> eBay
        if "raro" in publico or "colecion" in publico:
            return self.cascata_marketplaces["niveis"][4]  # EBAY
        
        # Produto da China/dropshipping -> AliExpress
        if "china" in publico or "dropshipping" in publico:
            return self.cascata_marketplaces["niveis"][5]  # ALIEXPRESS
        
        # Produto de baixo/médio valor + Brasil -> Shopee
        if valor < 200 and "brasil" in publico:
            return self.cascata_marketplaces["niveis"][0]  # SHOPEE
        
        # Default: Mercado Livre (amplo alcance)
        return self.cascata_marketplaces["niveis"][1]  # MERCADO_LIVRE

    def executar_tarefa_unificada(self, tarefa):
        """
        Executa tarefa usando a cascata apropriada.
        """
        cascata = self.selecionar_cascata(tarefa)
        
        if cascata == self.cascata_apis:
            nivel = self.selecionar_nivel_api(tarefa)
        else:
            nivel = self.selecionar_nivel_marketplace(tarefa)
        
        resultado = {
            "tarefa": tarefa,
            "cascata_usada": cascata["nome"],
            "nivel_selecionado": nivel["nome"],
            "timestamp": datetime.now().isoformat(),
            "status": "SELECIONADO"
        }
        
        # Registra métrica
        self._registrar_metrica(resultado)
        
        return resultado

    def _registrar_metrica(self, resultado):
        """Registra métrica de execução."""
        metricas = self._carregar_metricas()
        metricas.append(resultado)
        self._salvar_metricas(metricas)

    def _carregar_metricas(self):
        """Carrega métricas."""
        try:
            if self.metricas_path.exists():
                with open(self.metricas_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_metricas(self, metricas):
        """Salva métricas."""
        self.metricas_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.metricas_path, 'w', encoding='utf-8') as f:
            json.dump(metricas, f, indent=4, ensure_ascii=False)

    def obter_estatisticas(self):
        """Retorna estatísticas unificadas."""
        metricas = self._carregar_metricas()
        
        if not metricas:
            return {"total_execucoes": 0, "mensagem": "Nenhuma execução registrada."}
        
        total = len(metricas)
        
        # Contagem por cascata
        por_cascata = {}
        for m in metricas:
            cascata = m.get("cascata_usada", "desconhecida")
            por_cascata[cascata] = por_cascata.get(cascata, 0) + 1
        
        # Contagem por nível
        por_nivel = {}
        for m in metricas:
            nivel = m.get("nivel_selecionado", "desconhecido")
            por_nivel[nivel] = por_nivel.get(nivel, 0) + 1
        
        return {
            "total_execucoes": total,
            "uso_por_cascata": por_cascata,
            "uso_por_nivel": por_nivel,
            "ultima_execucao": metricas[-1] if metricas else None
        }

    def listar_cascatas(self):
        """Lista todas as cascatas."""
        return {
            "cascata_apis": self.cascata_apis,
            "cascata_marketplaces": self.cascata_marketplaces
        }

CASCADE_UNIFIED = CascadeUnified()
