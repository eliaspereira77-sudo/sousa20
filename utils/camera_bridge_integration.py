"""
SOUSA 2.0 - Integração Câmera + Ponte Neural (utils/camera_bridge_integration.py)
Função: Conectar olhos físicos (câmera) com olhos digitais (Observer) e braço (Sousaileon).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.camera_agent import CAMERA_AGENT
from utils.observer_agent import OBSERVER
from utils.sousaileon_bridge import SOUSAILEON_BRIDGE

class CameraBridgeIntegration:
    def __init__(self):
        self.camera = CAMERA_AGENT
        self.observer = OBSERVER
        self.bridge = SOUSAILEON_BRIDGE

    def ver_mundo_real_e_agir(self, instrucao=None):
        """
        Combina visão digital + visão física + ação.
        """
        # 1. Visão Digital (sistema de arquivos, clipboard)
        visao_digital = self.observer.abrir_olhos()
        
        # 2. Visão Física (câmera)
        visao_fisica = self.camera.capturar_e_analisar(camera_id=0)
        
        # 3. Combina visões
        visao_completa = {
            "digital": visao_digital,
            "fisica": visao_fisica,
            "timestamp": visao_digital.get("timestamp")
        }
        
        # 4. Decide ação baseada em ambas as visões
        if instrucao:
            acao = self.bridge._interpretar_instrucao(instrucao, visao_completa)
        else:
            acao = self._decidir_acao_completa(visao_completa)
        
        # 5. Executa ação
        resultado = self.bridge._executar_acao(acao)
        
        return {
            "visao_completa": visao_completa,
            "acao": acao,
            "resultado": resultado
        }

    def _decidir_acao_completa(self, visao_completa):
        """Decide ação baseada em visão digital + física."""
        # Se há QR Code na visão física, sugere processar
        if visao_completa["fisica"].get("status") == "SUCESSO" and "QR Code" in visao_completa["fisica"].get("mensagem", ""):
            return {
                "tipo": "PROCESSAR_QR_CODE",
                "dados": visao_completa["fisica"]
            }
        
        # Se há movimento detectado, sugere verificar
        if "movimento" in visao_completa["fisica"].get("mensagem", "").lower():
            return {
                "tipo": "VERIFICAR_MOVIMENTO",
                "dados": visao_completa["fisica"]
            }
        
        # Default: ação baseada na visão digital
        return self.bridge._decidir_acao_automatica(visao_completa["digital"])

CAMERA_BRIDGE = CameraBridgeIntegration()
