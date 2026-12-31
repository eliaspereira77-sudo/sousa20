"""
SOUSA 2.0 - Sistema de Cascata de APIs (utils/api_cascade.py)
Função: Garantir resiliência e eficiência máxima no uso de recursos de IA.
Princípio: Se uma API falha, a próxima assume automaticamente. Zero interrupção.

Hierarquia da Cascata (do mais barato ao mais caro):
  Nível 1: CACHE LOCAL (zero custo, instantâneo)
  Nível 2: OLLAMA LOCAL - modelo pequeno (custo zero, rápido)
  Nível 3: OLLAMA SOUSA COMPUTER - modelo médio (custo zero, nuvem)
  Nível 4: FRELLMALPI - bilhões de tokens (máximo poder)
  Nível 5: APIs GRATUITAS EXTERNAS (Hugging Face, Groq free tier)
  Nível 6: FALLBACK GRACIOSO (adiar ou notificar Fundador)
"""
import json
import time
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("ApiCascade")

class ApiCascade:
    def __init__(self):
        self.cofre_path = Path("SOUSA_COFRE_CHAVES.json")
        self.dna_path = Path("SOUSA_MEMORIA_DNA.json")
        self.metricas_path = Path("data/cascade_metrics.json")
        self.status = "OPERANTE"
        
        # Hierarquia da cascata (ordem de tentativa)
        self.niveis = [
            {
                "id": "CACHE_LOCAL",
                "nome": "Cache Local",
                "custo": 0,
                "velocidade": "INSTANTANEO",
                "capacidade": "LIMITADA",
                "descricao": "Respostas cacheadas de consultas anteriores"
            },
            {
                "id": "OLLAMA_LOCAL_PEQUENO",
                "nome": "Ollama Local (Modelo Pequeno)",
                "custo": 0,
                "velocidade": "RAPIDO",
                "capacidade": "TAREFAS_SIMPLES",
                "modelos": ["llama3.2:1b", "phi3:mini", "tinyllama"],
                "descricao": "Tarefas simples no desktop local"
            },
            {
                "id": "OLLAMA_SOUSA_COMPUTER",
                "nome": "Ollama SOUSA COMPUTER (Modelo Médio)",
                "custo": 0,
                "velocidade": "MEDIO",
                "capacidade": "TAREFAS_MEDIAS",
                "modelos": ["llama3.1:8b", "mistral:7b", "gemma2:9b"],
                "descricao": "Tarefas médias na nuvem GCP"
            },
            {
                "id": "FRELLMALPI",
                "nome": "FRELLMALPI (Bilhões de Tokens)",
                "custo": "ALTO",
                "velocidade": "LENTO",
                "capacidade": "TAREFAS_COMPLEXAS",
                "descricao": "Máximo poder para tarefas complexas"
            },
            {
                "id": "APIS_GRATUITAS_EXTERNAS",
                "nome": "APIs Gratuitas Externas",
                "custo": 0,
                "velocidade": "VARIADO",
                "capacidade": "FALLBACK",
                "provedores": ["Hugging Face", "Groq Free Tier", "OpenRouter Free"],
                "descricao": "APIs gratuitas como último recurso"
            },
            {
                "id": "FALLBACK_GRACIOSO",
                "nome": "Fallback Gracioso",
                "custo": 0,
                "velocidade": "IMEDIATO",
                "capacidade": "NOTIFICACAO",
                "descricao": "Adiar tarefa ou notificar Fundador"
            }
        ]
        
        logger.info("ApiCascade inicializada. 6 níveis de resiliência ativos.")

    def selecionar_nivel(self, tarefa):
        """
        Seleciona o nível ideal da cascata baseado na tarefa.
        Lógica inteligente: tarefa certa -> recurso certo.
        """
        tipo = tarefa.get("tipo", "").lower()
        complexidade = tarefa.get("complexidade", "media").lower()
        urgencia = tarefa.get("urgencia", "media").lower()
        
        # Tarefa simples + urgente -> CACHE ou OLLAMA pequeno
        if complexidade == "simples" and urgencia == "alta":
            return self.niveis[1]  # OLLAMA_LOCAL_PEQUENO
        
        # Tarefa simples + não urgente -> CACHE
        if complexidade == "simples":
            return self.niveis[0]  # CACHE_LOCAL
        
        # Tarefa complexa + urgente -> FRELLMALPI
        if complexidade == "complexa" and urgencia == "alta":
            return self.niveis[3]  # FRELLMALPI
        
        # Tarefa complexa + não urgente -> OLLAMA SOUSA COMPUTER
        if complexidade == "complexa":
            return self.niveis[2]  # OLLAMA_SOUSA_COMPUTER
        
        # Tarefa média -> OLLAMA LOCAL modelo médio
        if complexidade == "media":
            return self.niveis[1]  # OLLAMA_LOCAL_PEQUENO (upgrade para médio se disponível)
        
        # Default: OLLAMA LOCAL
        return self.niveis[1]

    def executar_cascata(self, tarefa):
        """
        Executa a tarefa tentando cada nível da cascata em ordem.
        Se um nível falha, tenta o próximo automaticamente.
        """
        nivel_inicial = self.selecionar_nivel(tarefa)
        inicio = time.time()
        
        resultado = {
            "tarefa": tarefa,
            "nivel_inicial": nivel_inicial["id"],
            "tentativas": [],
            "status": "EM_EXECUCAO",
            "tempo_total": 0
        }
        
        # Tenta cada nível a partir do selecionado
        indice_inicial = next((i for i, n in enumerate(self.niveis) if n["id"] == nivel_inicial["id"]), 0)
        
        for i in range(indice_inicial, len(self.niveis)):
            nivel = self.niveis[i]
            tentativa = {
                "nivel": nivel["id"],
                "nome": nivel["nome"],
                "status": "TENTANDO",
                "tempo": 0
            }
            
            inicio_tentativa = time.time()
            
            try:
                # Simula execução (em produção, chamaria a API real)
                sucesso = self._tentar_nivel(nivel, tarefa)
                tentativa["tempo"] = round(time.time() - inicio_tentativa, 3)
                
                if sucesso:
                    tentativa["status"] = "SUCESSO"
                    resultado["tentativas"].append(tentativa)
                    resultado["nivel_final"] = nivel["id"]
                    resultado["status"] = "CONCLUIDO"
                    resultado["tempo_total"] = round(time.time() - inicio, 3)
                    
                    logger.info(f"Tarefa concluída no nível: {nivel['id']}")
                    self._registrar_metrica(tarefa, nivel, resultado["tempo_total"], True)
                    return resultado
                else:
                    tentativa["status"] = "FALHOU"
                    resultado["tentativas"].append(tentativa)
                    logger.warning(f"Nível {nivel['id']} falhou. Tentando próximo...")
                    
            except Exception as e:
                tentativa["status"] = f"ERRO: {str(e)}"
                tentativa["tempo"] = round(time.time() - inicio_tentativa, 3)
                resultado["tentativas"].append(tentativa)
                logger.error(f"Erro no nível {nivel['id']}: {e}")
        
        # Todos os níveis falharam
        resultado["status"] = "FALHA_TOTAL"
        resultado["nivel_final"] = "FALLBACK_GRACIOSO"
        resultado["tempo_total"] = round(time.time() - inicio, 3)
        self._registrar_metrica(tarefa, self.niveis[-1], resultado["tempo_total"], False)
        
        return resultado

    def _tentar_nivel(self, nivel, tarefa):
        """
        Simula tentativa de execução em um nível.
        Em produção, chamaria a API real.
        """
        # Simulação: 80% de chance de sucesso em cada nível
        import random
        return random.random() < 0.8

    def _registrar_metrica(self, tarefa, nivel, tempo, sucesso):
        """Registra métrica de execução da cascata."""
        metricas = self._carregar_metricas()
        
        entrada = {
            "timestamp": datetime.now().isoformat(),
            "tarefa": tarefa.get("tipo", "desconhecida"),
            "nivel_usado": nivel["id"],
            "custo": nivel["custo"],
            "tempo_execucao": tempo,
            "sucesso": sucesso
        }
        
        metricas.append(entrada)
        self._salvar_metricas(metricas)

    def _carregar_metricas(self):
        """Carrega métricas da cascata."""
        try:
            if self.metricas_path.exists():
                with open(self.metricas_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_metricas(self, metricas):
        """Salva métricas da cascata."""
        self.metricas_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.metricas_path, 'w', encoding='utf-8') as f:
            json.dump(metricas, f, indent=4, ensure_ascii=False)

    def obter_estatisticas(self):
        """Retorna estatísticas de uso da cascata."""
        metricas = self._carregar_metricas()
        
        if not metricas:
            return {"total_execucoes": 0, "mensagem": "Nenhuma execução registrada ainda."}
        
        total = len(metricas)
        sucessos = sum(1 for m in metricas if m.get("sucesso"))
        tempo_medio = sum(m.get("tempo_execucao", 0) for m in metricas) / total
        
        # Contagem por nível
        por_nivel = {}
        for m in metricas:
            nivel = m.get("nivel_usado", "desconhecido")
            por_nivel[nivel] = por_nivel.get(nivel, 0) + 1
        
        return {
            "total_execucoes": total,
            "taxa_sucesso": round((sucessos / total) * 100, 2),
            "tempo_medio": round(tempo_medio, 3),
            "uso_por_nivel": por_nivel
        }

    def listar_niveis(self):
        """Lista todos os níveis da cascata."""
        return self.niveis

API_CASCADE = ApiCascade()
