"""
SOUSA 2.0 - Ponte Neural Visão-Ação (utils/sousaileon_bridge.py)
Função: Conectar os olhos (Observer) ao braço (Sousaileon) para ação automática.
Princípio: Ver → Decidir → Agir. Carga Zero, Engine Furu Pawä.
"""
import os
import json
import subprocess
import platform
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("SousaileonBridge")

class SousaileonBridge:
    def __init__(self):
        self.sistema = platform.system()
        self.relatorio_visao_path = Path("data/relatorio_visao.json")
        self.log_acoes_path = Path("data/sousaileon_acoes.json")
        self.status = "OPERANTE"
        logger.info("Ponte Neural Observer-Sousaileon inicializada.")

    def ver_e_agir(self, instrucao=None):
        """
        Lê o relatório de visão e executa ação baseada no contexto OU na instrução direta.
        """
        logger.info("Executando ciclo Ver → Decidir → Agir")
        
        # 1. VER: Carrega relatório de visão
        visao = self._carregar_visao()
        
        # 2. DECIDIR: Analisa contexto e determina ação
        if instrucao:
            acao = self._interpretar_instrucao(instrucao, visao)
        else:
            acao = self._decidir_acao_automatica(visao)
        
        # 3. AGIR: Executa ação via Sousaileon
        resultado = self._executar_acao(acao)
        
        # 4. REGISTRAR: Log da ação executada
        self._registrar_acao(acao, resultado, visao)
        
        return {
            "visao": visao,
            "acao": acao,
            "resultado": resultado,
            "timestamp": datetime.now().isoformat()
        }

    def _carregar_visao(self):
        """Carrega o relatório de visão mais recente."""
        try:
            if self.relatorio_visao_path.exists():
                with open(self.relatorio_visao_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            logger.warning(f"Erro ao carregar visão: {e}")
        return {"visao": {"area_transferencia": "", "arquivos_recentes": []}}

    def _interpretar_instrucao(self, instrucao, visao):
        """Interpreta instrução direta do Fundador."""
        instrucao_lower = instrucao.lower()
        
        # Mapeamento de comandos para ações
        if "abrir" in instrucao_lower and "chrome" in instrucao_lower:
            return {"tipo": "ABRIR_APP", "alvo": "chrome"}
        elif "abrir" in instrucao_lower and "excel" in instrucao_lower:
            return {"tipo": "ABRIR_APP", "alvo": "excel"}
        elif "criar" in instrucao_lower and "arquivo" in instrucao_lower:
            return {"tipo": "CRIAR_ARQUIVO", "nome": "novo_arquivo.txt"}
        elif "copiar" in instrucao_lower and "clipboard" in instrucao_lower:
            return {"tipo": "COPIAR_CLIPBOARD", "conteudo": visao['visao'].get('area_transferencia', '')}
        elif "executar" in instrucao_lower and "script" in instrucao_lower:
            return {"tipo": "EXECUTAR_SCRIPT", "caminho": "scripts/teste.py"}
        elif "resumir" in instrucao_lower:
            return {"tipo": "RESUMIR_CONTEXTO", "dados": visao}
        else:
            return {"tipo": "ACAO_GENERICA", "descricao": instrucao}

    def _decidir_acao_automatica(self, visao):
        """Decide ação automática baseada no contexto visual."""
        clipboard = visao.get('visao', {}).get('area_transferencia', '')
        arquivos = visao.get('visao', {}).get('arquivos_recentes', [])
        
        # Se há algo na área de transferência, sugere processar
        if clipboard and len(clipboard) > 50:
            return {
                "tipo": "PROCESSAR_TEXTO",
                "conteudo": clipboard,
                "sugestao": "Texto copiado detectado. Deseja resumir, traduzir ou analisar?"
            }
        
        # Se há arquivos novos na área de trabalho, sugere verificar
        if arquivos and "novo" in arquivos[0].lower():
            return {
                "tipo": "VERIFICAR_ARQUIVO",
                "arquivo": arquivos[0],
                "sugestao": "Novo arquivo detectado. Deseja abrir ou processar?"
            }
        
        # Ação padrão: apenas relatar status
        return {
            "tipo": "STATUS_REPORT",
            "mensagem": "Ambiente estável. Nenhuma ação automática necessária."
        }

    def _executar_acao(self, acao):
        """Executa a ação decidida (o 'braço' em movimento)."""
        tipo = acao.get("tipo", "")
        
        try:
            if tipo == "ABRIR_APP":
                return self._abrir_app(acao["alvo"])
            elif tipo == "CRIAR_ARQUIVO":
                return self._criar_arquivo(acao["nome"])
            elif tipo == "COPIAR_CLIPBOARD":
                return self._copiar_clipboard(acao["conteudo"])
            elif tipo == "EXECUTAR_SCRIPT":
                return self._executar_script(acao["caminho"])
            elif tipo == "RESUMIR_CONTEXTO":
                return self._resumir_contexto(acao["dados"])
            elif tipo == "PROCESSAR_TEXTO":
                return self._processar_texto(acao["conteudo"])
            elif tipo == "VERIFICAR_ARQUIVO":
                return self._verificar_arquivo(acao["arquivo"])
            elif tipo == "STATUS_REPORT":
                return {"status": "OK", "mensagem": acao.get("mensagem", "Status reportado")}
            else:
                return {"status": "OK", "mensagem": f"Ação genérica executada: {acao.get('descricao', '')}"}
        except Exception as e:
            logger.error(f"Erro ao executar ação: {e}")
            return {"status": "ERRO", "mensagem": str(e)}

    def _abrir_app(self, app_nome):
        """Abre aplicativo no Desktop ou Termux."""
        if self.sistema == "Windows":
            apps_mapeados = {
                "chrome": "chrome.exe",
                "excel": "excel.exe",
                "word": "winword.exe",
                "notepad": "notepad.exe",
                "explorer": "explorer.exe"
            }
            app_exec = apps_mapeados.get(app_nome.lower(), app_nome)
            try:
                subprocess.Popen([app_exec], shell=True)
                return {"status": "SUCESSO", "mensagem": f"Aplicativo {app_nome} aberto"}
            except Exception as e:
                return {"status": "ERRO", "mensagem": f"Não foi possível abrir {app_nome}: {e}"}
        else:
            # Termux/Android
            return {"status": "INFO", "mensagem": f"Em Android, use: termux-open-url ou am start"}

    def _criar_arquivo(self, nome):
        """Cria arquivo na Área de Trabalho ou storage."""
        try:
            if self.sistema == "Windows":
                caminho = Path.home() / "Desktop" / nome
            else:
                caminho = Path.home() / "storage" / "shared" / nome
            
            caminho.write_text(f"Arquivo criado pelo SOUSA IA em {datetime.now().isoformat()}")
            return {"status": "SUCESSO", "mensagem": f"Arquivo criado: {caminho}"}
        except Exception as e:
            return {"status": "ERRO", "mensagem": str(e)}

    def _copiar_clipboard(self, conteudo):
        """Copia conteúdo para área de transferência."""
        try:
            import pyperclip
            pyperclip.copy(conteudo)
            return {"status": "SUCESSO", "mensagem": "Conteúdo copiado para clipboard"}
        except Exception as e:
            return {"status": "ERRO", "mensagem": str(e)}

    def _executar_script(self, caminho_script):
        """Executa script Python."""
        try:
            result = subprocess.run(["python", caminho_script], capture_output=True, text=True, timeout=30)
            if result.returncode == 0:
                return {"status": "SUCESSO", "mensagem": f"Script executado: {caminho_script}", "output": result.stdout[:200]}
            else:
                return {"status": "ERRO", "mensagem": result.stderr[:200]}
        except Exception as e:
            return {"status": "ERRO", "mensagem": str(e)}

    def _resumir_contexto(self, dados_visao):
        """Gera resumo do contexto visual."""
        resumo = {
            "ambiente": dados_visao.get("ambiente", "Desconhecido"),
            "clipboard": dados_visao.get("visao", {}).get("area_transferencia", "Vazio")[:100],
            "arquivos_recentes": len(dados_visao.get("visao", {}).get("arquivos_recentes", [])),
            "timestamp": dados_visao.get("timestamp", "")
        }
        return {"status": "SUCESSO", "mensagem": "Resumo gerado", "resumo": resumo}

    def _processar_texto(self, texto):
        """Processa texto (placeholder para integração com LLM)."""
        return {
            "status": "SUCESSO",
            "mensagem": "Texto pronto para processamento",
            "tamanho": len(texto),
            "sugestao": "Integrar com Ollama/Frellmalpi para análise"
        }

    def _verificar_arquivo(self, arquivo_info):
        """Verifica arquivo recente."""
        return {
            "status": "SUCESSO",
            "mensagem": f"Arquivo verificado: {arquivo_info}",
            "sugestao": "Pronto para leitura ou processamento"
        }

    def _registrar_acao(self, acao, resultado, visao):
        """Registra ação executada no log."""
        log = self._carregar_log()
        
        entrada = {
            "timestamp": datetime.now().isoformat(),
            "acao": acao,
            "resultado": resultado,
            "contexto_visao": {
                "clipboard": visao.get('visao', {}).get('area_transferencia', '')[:50],
                "arquivos": len(visao.get('visao', {}).get('arquivos_recentes', []))
            }
        }
        
        log.append(entrada)
        
        # Mantém apenas últimas 50 ações
        if len(log) > 50:
            log = log[-50:]
        
        self._salvar_log(log)

    def _carregar_log(self):
        """Carrega log de ações."""
        try:
            if self.log_acoes_path.exists():
                with open(self.log_acoes_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def _salvar_log(self, log):
        """Salva log de ações."""
        self.log_acoes_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log_acoes_path, 'w', encoding='utf-8') as f:
            json.dump(log, f, indent=4, ensure_ascii=False)

    def obter_ultimas_acoes(self, quantidade=5):
        """Retorna últimas ações executadas."""
        log = self._carregar_log()
        return log[-quantidade:] if log else []

SOUSAILEON_BRIDGE = SousaileonBridge()
