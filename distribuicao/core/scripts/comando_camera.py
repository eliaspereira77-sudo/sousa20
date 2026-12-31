"""
SOUSA 2.0 - Comando de Câmera (scripts/comando_camera.py)
Uso: python scripts/comando_camera.py foto
     python scripts/comando_camera.py movimento
     python scripts/comando_camera.py qr
     python scripts/comando_camera.py listar
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.camera_agent import CAMERA_AGENT

def main():
    if len(sys.argv) < 2:
        print("\n  📷 USO: python scripts/comando_camera.py [comando]")
        print("  Comandos disponíveis:")
        print("    • foto       - Captura uma foto")
        print("    • movimento  - Detecta movimento por 5 segundos")
        print("    • qr         - Lê QR Code")
        print("    • listar     - Lista câmeras disponíveis")
        print("    • analisar   - Captura e prepara para análise com LLM")
        return
    
    comando = sys.argv[1].lower()
    
    print("\n" + "="*80)
    print(f"  📷 CÂMERA SOUSA IA: {comando.upper()}")
    print("="*80 + "\n")
    
    if comando == "foto":
        resultado = CAMERA_AGENT.capturar_foto(camera_id=0, salvar=True)
    elif comando == "movimento":
        resultado = CAMERA_AGENT.detectar_movimento(camera_id=0, duracao_segundos=5)
    elif comando == "qr":
        resultado = CAMERA_AGENT.ler_qr_code(camera_id=0)
    elif comando == "listar":
        resultado = CAMERA_AGENT.listar_cameras_disponiveis()
    elif comando == "analisar":
        resultado = CAMERA_AGENT.capturar_e_analisar(camera_id=0)
    else:
        resultado = {"status": "ERRO", "mensagem": f"Comando desconhecido: {comando}"}
    
    print(f"  Status: {resultado.get('status')}")
    print(f"  Mensagem: {resultado.get('mensagem')}")
    
    for chave, valor in resultado.items():
        if chave not in ["status", "mensagem"]:
            print(f"  {chave}: {valor}")
    
    print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    main()
