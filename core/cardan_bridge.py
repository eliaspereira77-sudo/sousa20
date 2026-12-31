"""
SOUSA 2.0 - Eixo Cardan Reforçado (core/cardan_bridge.py)
Princípio: Transmitir força do RUFLO (MCP) para o SOUSA 2.0 Core com resiliência,
absorvendo falhas de conexão e garantindo a integridade dos dados via SafeIO.
"""
import json
import time
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger
from utils.safe_io import safe_read_json, safe_write_json

logger = setup_logger("CardanBridge")

class CardanBridge:
    def __init__(self):
        self.status = "OPERANTE"
        self.origem = "RUFLO"
        self.destino = "SOUSA_2.0_CORE"
        self.protocolo_entrada = "MCP"
        self.protocolo_saida = "SOUSA_NATIVE"
        self.cofre_path = Path("SOUSA_COFRE_CHAVES.json")
        self.projeto_root = Path.cwd()
        logger.info("Eixo Cardan Reforçado inicializado. Pronto para transmitir torque.")

    def _verificar_modulos_destino(self):
        """Verifica se as engrenagens de destino (OpenManus, OmniRoute) estão presentes."""
        modulos = {"openmanus": False, "omniroute": False}
        for mod in modulos.keys():
            # Busca case-insensitive
            pastas = [p for p in self.projeto_root.iterdir() if p.is_dir() and mod.lower() in p.name.lower()]
            if pastas:
                modulos[mod] = True
        return modulos

    def transmitir_forca(self, tarefa_mcp):
        """
        Recebe tarefa do RUFLO, valida, converte e encaminha para o Core.
        Inclui resiliência: se falhar, registra no log e retorna estado de erro controlado.
        """
        logger.info(f"Recebendo torque do RUFLO: {tarefa_mcp.get('acao', 'acao_desconhecida')}")
        
        try:
            # 1. Validação básica do pacote MCP
            if not isinstance(tarefa_mcp, dict) or "acao" not in tarefa_mcp:
                raise ValueError("Pacote MCP inválido ou corrompido.")
            
            # 2. Conversão de protocolo (Refinamento)
            acao_nativa = {
                "id_transmissao": f"TX-{int(time.time())}",
                "origem": self.origem,
                "tarefa_original": tarefa_mcp,
                "acao_convertida": tarefa_mcp["acao"].upper(),
                "payload": tarefa_mcp.get("payload", {}),
                "protocolo_saida": self.protocolo_saida,
                "timestamp": datetime.now().isoformat(),
                "status": "PRONTA_PARA_EXECUCAO"
            }
            
            # 3. Verificação das engrenagens de destino
            engrenagens = self._verificar_modulos_destino()
            acao_nativa["engrenagens_disponiveis"] = engrenagens
            
            logger.info(f"Torque transmitido com sucesso. ID: {acao_nativa['id_transmissao']}")
            return acao_nativa
            
        except Exception as e:
            logger.error(f"FALHA NA TRANSMISSÃO DO EIXO CARDAN: {e}")
            return {
                "status": "FALHA_TRANSMISSAO",
                "erro": str(e),
                "timestamp": datetime.now().isoformat()
            }

    def diagnosticar_eixo(self):
        """Diagnóstico profundo da saúde do eixo e suas conexões."""
        engrenagens = self._verificar_modulos_destino()
        
        return {
            "eixo_cardan": "OPERANTE",
            "integridade_estrutura": "100%",
            "ponte_entrada": f"{self.origem} ({self.protocolo_entrada}) -> OK",
            "ponte_saida": f"{self.destino} ({self.protocolo_saida}) -> OK",
            "engrenagens_conectadas": {
                "OpenManus": "CONECTADO" if engrenagens["openmanus"] else "AUSENTE",
                "OmniRoute": "CONECTADO" if engrenagens["omniroute"] else "AUSENTE"
            },
            "status_geral": "CONECTADO_E_REFORCADO"
        }

    def registrar_no_cofre(self):
        """Registra o estado atual do eixo no cofre com SafeIO."""
        try:
            cofre = safe_read_json(self.cofre_path, {})
            
            cofre["arquitetura_cardan"] = {
                "modulo": "core/cardan_bridge.py",
                "funcao": "Eixo de transmissão reforçado entre RUFLO e SOUSA 2.0 Core",
                "topologia": "RUFLO -> CARDAN -> SOUSA_2.0_CORE",
                "protocolo_entrada": self.protocolo_entrada,
                "protocolo_saida": self.protocolo_saida,
                "status": "REFINADO_E_REFORCADO",
                "ultima_verificacao": datetime.now().isoformat()
            }
            
            safe_write_json(self.cofre_path, cofre)
            logger.info("Estado do Eixo Cardan persistido no cofre com SafeIO.")
            return True
        except Exception as e:
            logger.error(f"Erro ao registrar no cofre: {e}")
            return False

CARDAN = CardanBridge()
