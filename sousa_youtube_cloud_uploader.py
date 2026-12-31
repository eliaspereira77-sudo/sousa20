import os
import sys
import json
import argparse
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def autenticar_youtube():
    token_raw = os.getenv("YOUTUBE_TOKEN_JSON")
    if not token_raw:
        raise ValueError("Secret YOUTUBE_TOKEN_JSON não encontrado nas variáveis de ambiente.")

    token_info = json.loads(token_raw)
    creds = Credentials.from_authorized_user_info(token_info, SCOPES)

    if creds.expired and creds.refresh_token:
        print("[SOUSA YT NUVEM] Renovando access_token automaticamente...")
        creds.refresh(Request())

    return build("youtube", "v3", credentials=creds)


def ler_metadados(caminho_txt: str):
    titulo = "SOUSA 2.0 - Nostalgia Anos 80 #Shorts"
    descricao = "Conteúdo produzido pelo ecossistema SOUSA 2.0 #nostalgia #anos80 #Shorts"
    if os.path.isfile(caminho_txt):
        with open(caminho_txt, "r", encoding="utf-8") as f:
            linhas = [l.strip() for l in f.readlines() if l.strip()]
        if linhas:
            titulo = linhas[0][:95]
            descricao = "\n".join(linhas[1:]) if len(linhas) > 1 else linhas[0]
    if "#shorts" not in titulo.lower() and "#shorts" not in descricao.lower():
        descricao = f"{descricao}\n\n#Shorts"
    return titulo, descricao


def publicar_video(caminho_video: str, caminho_txt: str, privacidade: str = "public"):
    if not os.path.isfile(caminho_video):
        raise FileNotFoundError(f"Vídeo não encontrado: {caminho_video}")

    titulo, descricao = ler_metadados(caminho_txt)
    youtube = autenticar_youtube()

    corpo = {
        "snippet": {
            "title": titulo,
            "description": descricao,
            "tags": ["nostalgia", "anos80", "tokusatsu", "shorts", "sousa20"],
            "categoryId": "24",  # Entretenimento
        },
        "status": {
            "privacyStatus": privacidade,
            "selfDeclaredMadeForKids": False,
        },
    }

    media = MediaFileUpload(caminho_video, chunksize=-1, resumable=True, mimetype="video/mp4")
    print(f"[SOUSA YT NUVEM] Enviando '{titulo}' ({privacidade})...")
    request = youtube.videos().insert(part="snippet,status", body=corpo, media_body=media)

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"[SOUSA YT NUVEM] Progresso: {int(status.progress() * 100)}%")

    video_id = response.get("id")
    print(f"[SOUSA YT NUVEM] Publicado com sucesso! URL: https://youtube.com/shorts/{video_id}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Uploader YouTube em Nuvem - SOUSA 2.0")
    parser.add_argument("--video", default="videos/sousa_auto_video.mp4")
    parser.add_argument("--txt", default="videos/sousa_auto_video.txt")
    parser.add_argument("--privacidade", default="public", choices=["public", "unlisted", "private"])
    args = parser.parse_args()
    publicar_video(args.video, args.txt, args.privacidade)
