"""
SOUSA 2.0 - Agente de Câmera (utils/camera_agent.py)
Função: Ser os "olhos físicos" do SOUSA IA no mundo real.
Suporta: Câmera do smartphone (Termux) + Webcam USB/IP (Windows)
Princípio: Visão computacional leve, Carga Zero, Engine Furu Pawä.
"""
import cv2
import json
import platform
import subprocess
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("CameraAgent")

class CameraAgent:
    def __init__(self):
        self.sistema = platform.system()
        self.fotos_path = Path("data/camera_fotos")
        self.fotos_path.mkdir(parents=True, exist_ok=True)
        self.status = "OPERANTE"
        logger.info(f"CameraAgent inicializado no ambiente: {self.sistema}")

    def capturar_foto(self, camera_id=0, salvar=True):
        """
        Captura uma foto da câmera especificada.
        camera_id: 0 = câmera padrão, 1 = câmera secundária, etc.
        """
        logger.info(f"Capturando foto da câmera {camera_id}...")
        
        try:
            # Abre a câmera
            cap = cv2.VideoCapture(camera_id)
            
            if not cap.isOpened():
                logger.error(f"Não foi possível abrir a câmera {camera_id}")
                return {"status": "ERRO", "mensagem": f"Câmera {camera_id} não disponível"}
            
            # Captura alguns frames para ajustar exposição
            for _ in range(5):
                cap.read()
            
            # Captura o frame
            ret, frame = cap.read()
            cap.release()
            
            if not ret or frame is None:
                return {"status": "ERRO", "mensagem": "Falha ao capturar frame"}
            
            # Salva a foto se solicitado
            if salvar:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                nome_arquivo = f"foto_{timestamp}.jpg"
                caminho_completo = self.fotos_path / nome_arquivo
                cv2.imwrite(str(caminho_completo), frame)
                
                logger.info(f"Foto salva: {caminho_completo}")
                
                return {
                    "status": "SUCESSO",
                    "mensagem": f"Foto capturada e salva",
                    "caminho": str(caminho_completo),
                    "dimensoes": f"{frame.shape[1]}x{frame.shape[0]}",
                    "timestamp": datetime.now().isoformat()
                }
            else:
                return {
                    "status": "SUCESSO",
                    "mensagem": "Foto capturada (não salva)",
                    "dimensoes": f"{frame.shape[1]}x{frame.shape[0]}"
                }
        
        except Exception as e:
            logger.error(f"Erro ao capturar foto: {e}")
            return {"status": "ERRO", "mensagem": str(e)}

    def detectar_movimento(self, camera_id=0, duracao_segundos=5):
        """
        Detecta movimento na câmera por um período determinado.
        """
        logger.info(f"Detectando movimento na câmera {camera_id} por {duracao_segundos}s...")
        
        try:
            cap = cv2.VideoCapture(camera_id)
            
            if not cap.isOpened():
                return {"status": "ERRO", "mensagem": "Câmera não disponível"}
            
            # Lê o primeiro frame como referência
            ret, frame_anterior = cap.read()
            if not ret:
                cap.release()
                return {"status": "ERRO", "mensagem": "Falha ao ler câmera"}
            
            frame_anterior_gray = cv2.cvtColor(frame_anterior, cv2.COLOR_BGR2GRAY)
            frame_anterior_gray = cv2.GaussianBlur(frame_anterior_gray, (21, 21), 0)
            
            movimento_detectado = False
            frames_com_movimento = 0
            total_frames = 0
            
            # Loop de detecção
            inicio = datetime.now()
            while (datetime.now() - inicio).seconds < duracao_segundos:
                ret, frame = cap.read()
                if not ret:
                    break
                
                total_frames += 1
                
                # Converte para grayscale e aplica blur
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                gray = cv2.GaussianBlur(gray, (21, 21), 0)
                
                # Calcula diferença entre frames
                frame_delta = cv2.absdiff(frame_anterior_gray, gray)
                thresh = cv2.threshold(frame_delta, 25, 255, cv2.THRESH_BINARY)[1]
                
                # Dilata para preencher buracos
                thresh = cv2.dilate(thresh, None, iterations=2)
                
                # Encontra contornos
                contornos, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                
                for contorno in contornos:
                    if cv2.contourArea(contorno) > 500:  # Threshold de área mínima
                        movimento_detectado = True
                        frames_com_movimento += 1
                        break
                
                frame_anterior_gray = gray
            
            cap.release()
            
            return {
                "status": "SUCESSO",
                "mensagem": "Detecção de movimento concluída",
                "movimento_detectado": movimento_detectado,
                "frames_analisados": total_frames,
                "frames_com_movimento": frames_com_movimento,
                "duracao": duracao_segundos,
                "timestamp": datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Erro na detecção de movimento: {e}")
            return {"status": "ERRO", "mensagem": str(e)}

    def ler_qr_code(self, camera_id=0):
        """
        Lê QR Code da câmera.
        """
        logger.info(f"Tentando ler QR Code da câmera {camera_id}...")
        
        try:
            cap = cv2.VideoCapture(camera_id)
            
            if not cap.isOpened():
                return {"status": "ERRO", "mensagem": "Câmera não disponível"}
            
            detector = cv2.QRCodeDetector()
            
            # Tenta ler por alguns segundos
            inicio = datetime.now()
            while (datetime.now() - inicio).seconds < 10:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Detecta QR Code
                data, bbox, _ = detector.detectAndDecode(frame)
                
                if data:
                    cap.release()
                    return {
                        "status": "SUCESSO",
                        "mensagem": "QR Code lido com sucesso",
                        "conteudo": data,
                        "timestamp": datetime.now().isoformat()
                    }
            
            cap.release()
            return {"status": "INFO", "mensagem": "Nenhum QR Code detectado em 10 segundos"}
        
        except Exception as e:
            logger.error(f"Erro ao ler QR Code: {e}")
            return {"status": "ERRO", "mensagem": str(e)}

    def listar_cameras_disponiveis(self, max_testadas=5):
        """
        Lista todas as câmeras disponíveis no sistema.
        """
        cameras = []
        
        for i in range(max_testadas):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                cameras.append({
                    "id": i,
                    "status": "DISPONÍVEL",
                    "resolucao": f"{int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}x{int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}"
                })
                cap.release()
        
        return {
            "total_cameras": len(cameras),
            "cameras": cameras,
            "timestamp": datetime.now().isoformat()
        }

    def capturar_e_analisar(self, camera_id=0):
        """
        Captura foto e analisa conteúdo básico (placeholder para integração com LLM).
        """
        resultado_foto = self.capturar_foto(camera_id, salvar=True)
        
        if resultado_foto["status"] == "SUCESSO":
            return {
                "status": "SUCESSO",
                "mensagem": "Foto capturada e pronta para análise",
                "caminho": resultado_foto["caminho"],
                "sugestao": "Integrar com Ollama/Frellmalpi para análise de imagem com visão computacional avançada"
            }
        
        return resultado_foto

CAMERA_AGENT = CameraAgent()
