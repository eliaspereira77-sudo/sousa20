import os
import sys
import json
import argparse
import subprocess
from datetime import datetime

from sousa_tiktok_studio_cdp import publicar_no_tiktok_studio
from sousa_rumble_cdp import publicar_no_rumble
from sousa_bitchute_cdp import publicar_no_bitchute

PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
LOG_ARQUIVO = os.path.join(PASTA_BASE, "log_disparos.json")


def disparar_youtube(caminho_video: str, titulo: str, legenda: str):
    script_yt = os.path.join(PASTA_BASE, "sousa_youtube_uploader_pro.py")
    if not os.path.isfile(script_yt):
        raise FileNotFoundError(f"Script do YouTube não encontrado em: {script_yt}")

    cmd = [
        sys.executable,
        script_yt,
        "--video", caminho_video,
        "--title", titulo,
        "--description", legenda,
    ]
    resultado = subprocess.run(cmd, capture_output=True, text=True)
    if resultado.returncode != 0:
        raise RuntimeError(resultado.stderr.strip() or resultado.stdout.strip())
    return resultado.stdout.strip()


def salvar_log(registro: dict):
    historico = []
    if os.path.isfile(LOG_ARQUIVO):
        try:
            with open(LOG_ARQUIVO, "r", encoding="utf-8") as f:
                historico = json.load(f)
        except Exception:
            historico = []

    historico.append(registro)
    with open(LOG_ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(historico, f, ensure_ascii=False, indent=2)


def executar_disparo_unificado(
    caminho_video: str,
    titulo: str,
    legenda: str,
    plataformas: list,
    auto_publicar: bool = False,
):
    if not os.path.isfile(caminho_video):
        print(f"[ERRO CRÍTICO] Vídeo não encontrado: {caminho_video}")
        sys.exit(1)

    resultados = {}
    print("\n" + "=" * 60)
    print(f"[SOUSA MULTI-UPLOADER] Vídeo: {os.path.basename(caminho_video)}")
    print(f"[SOUSA MULTI-UPLOADER] Alvos: {', '.join(plataformas)}")
    print(f"[SOUSA MULTI-UPLOADER] Modo: {'AUTOPILOT' if auto_publicar else 'SUPERVISÃO 0,01%'}")
    print("=" * 60 + "\n")

    etapas = [
        ("youtube", lambda: disparar_youtube(caminho_video, titulo, legenda)),
        ("tiktok", lambda: publicar_no_tiktok_studio(caminho_video, legenda, auto_publicar)),
        ("rumble", lambda: publicar_no_rumble(caminho_video, titulo, legenda, auto_publicar)),
        ("bitchute", lambda: publicar_no_bitchute(caminho_video, titulo, legenda, auto_publicar)),
    ]

    for nome, acao in etapas:
        if nome in plataformas:
            print(f">>> Iniciando {nome.upper()}...")
            try:
                acao()
                resultados[nome] = "OK"
                print(f"[OK] {nome.upper()} concluído.\n")
            except Exception as e:
                resultados[nome] = f"ERRO: {e}"
                print(f"[ERRO] Falha em {nome.upper()}: {e}\n")

    registro = {
        "data_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "video": caminho_video,
        "titulo": titulo,
        "auto_publicar": auto_publicar,
        "resultados": resultados,
    }
    salvar_log(registro)

    print("=" * 60)
    print("[RESUMO DO DISPARO]")
    for plat, status in resultados.items():
        print(f" - {plat.upper()}: {status}")
    print(f"Log salvo em: {LOG_ARQUIVO}")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Disparador Unificado SOUSA 2.0 (YouTube + TikTok + Rumble + BitChute)"
    )
    parser.add_argument("--video", required=True, help="Caminho completo do arquivo .mp4")
    parser.add_argument("--titulo", required=True, help="Título principal do vídeo")
    parser.add_argument("--legenda", default="", help="Legenda com hashtags")
    parser.add_argument(
        "--plataformas",
        default="youtube,tiktok,rumble,bitchute",
        help="Plataformas separadas por vírgula (ex: youtube,tiktok,rumble,bitchute)",
    )
    parser.add_argument("--auto", action="store_true", help="Publicar automaticamente")

    args = parser.parse_args()
    texto_legenda = args.legenda if args.legenda else args.titulo
    lista_plataformas = [p.strip().lower() for p in args.plataformas.split(",") if p.strip()]

    executar_disparo_unificado(
        caminho_video=args.video,
        titulo=args.titulo,
        legenda=texto_legenda,
        plataformas=lista_plataformas,
        auto_publicar=args.auto,
    )
