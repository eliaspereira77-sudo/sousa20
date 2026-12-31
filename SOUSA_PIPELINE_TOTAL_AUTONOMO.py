import os
import sys
import json
import webbrowser
import urllib.request
from pathlib import Path

from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

FILE_ID_DRIVE = "18H3H1dBJazpn8Zx2X34wXbnXcniWqAcw"
TITULO = "Como Usar Inteligencia Artificial no Celular Sem Gastar 1 Centavo"
DESCRICAO = "Aprenda a utilizar IA no smartphone a custo zero.\nBlog Tecnologia Viva: https://eliaspereiradesousa77.blogspot.com"
TAGS = ["ia no celular", "tecnologia viva", "sousa 2.0"]

base_dir = Path.cwd()
token_file = base_dir / "token_youtube.json"

def obter_video():
    candidatos = list(base_dir.glob("*.mp4"))
    if candidatos:
        print(f"[SOUSA IA] 🎥 Video encontrado na pasta: {candidatos[0].name}")
        return candidatos[0]

    pasta_downloads = Path.home() / "Downloads"
    if pasta_downloads.exists():
        candidatos_dl = list(pasta_downloads.glob("*avatar*.mp4")) or list(pasta_downloads.glob("*.mp4"))
        if candidatos_dl:
            print(f"[SOUSA IA] 🎥 Video encontrado em Downloads: {candidatos_dl[0].name}")
            return candidatos_dl[0]

    print("[SOUSA IA] 📥 Baixando arquivo da nuvem (4.5 MB)...")
    destino = base_dir / "meu_avatar.mp4"
    url = f"https://drive.usercontent.google.com/download?id={FILE_ID_DRIVE}&export=download"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp, open(destino, "wb") as f:
        f.write(resp.read())
    print("[SOUSA IA] ✅ Download concluido com sucesso!")
    return destino

def main():
    print("=" * 60)
    print("⚜️ SOUSA 2.0: DISPARO AUTONOMO PARA O YOUTUBE")
    print("=" * 60)

    if not token_file.exists():
        print("[SOUSA IA] ❌ token_youtube.json nao encontrado.")
        return

    with open(token_file, "r", encoding="utf-8") as f:
        info = json.load(f)
    creds = Credentials.from_authorized_user_info(info)

    video_path = obter_video()

    print("[SOUSA IA] 🚀 Enviando video para o canal do YouTube...")
    youtube = build("youtube", "v3", credentials=creds)

    body = {
        "snippet": {
            "title": TITULO,
            "description": DESCRICAO,
            "tags": TAGS,
            "categoryId": "28"
        },
        "status": {
            "privacyStatus": "unlisted",
            "selfDeclaredMadeForKids": False
        }
    }

    media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"[SOUSA IA] ⏳ Upload YouTube: {int(status.progress() * 100)}%")

    video_id = response.get("id")
    video_url = f"https://youtu.be/{video_id}"
    studio_url = "https://studio.youtube.com/channel/videos"

    print("=" * 60)
    print(f"[SOUSA IA] ✅ SUCESSO TOTAL: VÍDEO PUBLICADO NO YOUTUBE!")
    print(f"[SOUSA IA] 🔗 Link Direto: {video_url}")
    print(f"[SOUSA IA] 📊 Painel Studio: {studio_url}")
    print("=" * 60)

    webbrowser.open(video_url)
    webbrowser.open(studio_url)

if __name__ == "__main__":
    main()
