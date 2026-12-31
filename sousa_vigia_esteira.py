import os
import sys
import time
import shutil
import argparse
import subprocess
from datetime import datetime

PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_VIDEOS = os.path.join(PASTA_BASE, "videos")
PASTA_PUBLICADOS = os.path.join(PASTA_VIDEOS, "publicados")
SCRIPT_MULTI = os.path.join(PASTA_BASE, "sousa_multi_uploader.py")

INTERVALO_SEGUNDOS = 20


def garantir_pastas():
    os.makedirs(PASTA_VIDEOS, exist_ok=True)
    os.makedirs(PASTA_PUBLICADOS, exist_ok=True)


def arquivo_estavel(caminho: str, espera: float = 3.0) -> bool:
    """Garante que o vídeo terminou de ser renderizado/copiado antes de subir."""
    try:
        tamanho_1 = os.path.getsize(caminho)
        time.sleep(espera)
        tamanho_2 = os.path.getsize(caminho)
        return tamanho_1 > 0 and tamanho_1 == tamanho_2
    except OSError:
        return False


def montar_titulo_e_legenda(caminho_video: str):
    """Usa um .txt com o mesmo nome do vídeo se existir; senão, formata o nome do arquivo."""
    base = os.path.splitext(os.path.basename(caminho_video))[0]
    titulo = base.replace("_", " ").replace("-", " ").strip().title()
    legenda = f"{titulo} #nostalgia #anos80 #tokusatsu"

    arquivo_txt = os.path.splitext(caminho_video)[0] + ".txt"
    if os.path.isfile(arquivo_txt):
        with open(arquivo_txt, "r", encoding="utf-8") as f:
            linhas = [l.strip() for l in f.readlines() if l.strip()]
        if linhas:
            titulo = linhas[0]
            legenda = " ".join(linhas) if len(linhas) > 1 else linhas[0]

    return titulo, legenda


def mover_para_publicados(caminho_video: str):
    nome = os.path.basename(caminho_video)
    destino = os.path.join(PASTA_PUBLICADOS, nome)
    if os.path.exists(destino):
        carimbo = datetime.now().strftime("%Y%m%d_%H%M%S")
        base, ext = os.path.splitext(nome)
        destino = os.path.join(PASTA_PUBLICADOS, f"{base}_{carimbo}{ext}")
    shutil.move(caminho_video, destino)

    # Move também o .txt de legenda se existir
    arquivo_txt = os.path.splitext(caminho_video)[0] + ".txt"
    if os.path.isfile(arquivo_txt):
        shutil.move(arquivo_txt, os.path.splitext(destino)[0] + ".txt")

    print(f"[VIGIA] Vídeo movido para: {destino}")


def vigiar_esteira(plataformas: str, auto_publicar: bool):
    garantir_pastas()
    print("=" * 60)
    print(f"[SOUSA VIGIA ESTEIRA] Monitorando: {PASTA_VIDEOS}")
    print(f"[SOUSA VIGIA ESTEIRA] Plataformas: {plataformas}")
    print(f"[SOUSA VIGIA ESTEIRA] Modo: {'AUTOPILOT (--auto)' if auto_publicar else 'SUPERVISÃO 0,01%'}")
    print("Pressione Ctrl+C para encerrar.")
    print("=" * 60)

    while True:
        arquivos = sorted(
            f for f in os.listdir(PASTA_VIDEOS)
            if f.lower().endswith(".mp4") and os.path.isfile(os.path.join(PASTA_VIDEOS, f))
        )

        for nome in arquivos:
            caminho_video = os.path.join(PASTA_VIDEOS, nome)
            print(f"\n[VIGIA] Novo vídeo detectado: {nome}. Verificando integridade...")

            if not arquivo_estavel(caminho_video):
                print(f"[VIGIA] {nome} ainda está sendo gravado. Aguardando próximo ciclo.")
                continue

            titulo, legenda = montar_titulo_e_legenda(caminho_video)
            cmd = [
                sys.executable,
                SCRIPT_MULTI,
                "--video", caminho_video,
                "--titulo", titulo,
                "--legenda", legenda,
                "--plataformas", plataformas,
            ]
            if auto_publicar:
                cmd.append("--auto")

            print(f"[VIGIA] Disparando '{titulo}'...")
            resultado = subprocess.run(cmd)

            if resultado.returncode == 0:
                mover_para_publicados(caminho_video)
            else:
                print(f"[VIGIA] Disparo retornou erro (código {resultado.returncode}). Vídeo mantido na fila.")

        time.sleep(INTERVALO_SEGUNDOS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Vigia automático de esteira SOUSA 2.0")
    parser.add_argument(
        "--plataformas",
        default="youtube,tiktok,rumble,bitchute",
        help="Plataformas alvo separadas por vírgula",
    )
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Publica automaticamente sem pausar para revisão",
    )
    args = parser.parse_args()
    vigiar_esteira(args.plataformas, args.auto)
