import os
import sys
import json
from pathlib import Path

try:
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
except ImportError:
    print("[SOUSA] Instalando dependencias Google API...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "google-api-python-client", "google-auth-oauthlib"], check=True)
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube"
]

class SousaYoutubeUploaderUSB:
    def __init__(self, base_dir=None):
        self.base_dir = Path(base_dir) if base_dir else Path.cwd()
        self.token_file = self.base_dir / "token_youtube.json"
        self.client_secret_file = self._localizar_client_secret()
        self.service = None

    def _localizar_client_secret(self):
        candidatos = list(self.base_dir.glob("client_secret*.json")) + list(Path.cwd().glob("client_secret*.json"))
        if candidatos:
            return candidatos[0]
        return self.base_dir / "client_secret_699407887664-dv3g05vl5n0a7d3imf8op4kq45vjbvde.apps.googleusercontent.com.json"

    def autenticar(self):
        creds = None
        if self.token_file.exists():
            try:
                creds = Credentials.from_authorized_user_file(str(self.token_file), SCOPES)
            except Exception:
                pass

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not self.client_secret_file or not self.client_secret_file.exists():
                    raise FileNotFoundError(f"[SOUSA] Arquivo client_secret nao encontrado na pasta: {self.client_secret_file}")
                print(f"[SOUSA] 🔑 Abrindo autenticacao do Google com: {self.client_secret_file.name}...")
                flow = InstalledAppFlow.from_client_secrets_file(str(self.client_secret_file), SCOPES)
                creds = flow.run_local_server(port=0)

            with open(self.token_file, "w", encoding="utf-8") as token_out:
                token_out.write(creds.to_json())
            print("[SOUSA] ✅ Token persistente gravado com sucesso.")

        self.service = build("youtube", "v3", credentials=creds)
        return self.service

    def upload_video(self, video_path="meu avatar.mp4", titulo="Como Usar Inteligência Artificial no Celular Sem Gastar 1 Centavo", descricao="", tags=None, privacidade="unlisted"):
        if not self.service:
            self.autenticar()

        caminho_video = Path(video_path)
        if not caminho_video.exists():
            candidatos = list(Path.cwd().glob("*.mp4"))
            if candidatos:
                caminho_video = candidatos[0]
                print(f"[SOUSA] 🎥 Video identificado automaticamente: {caminho_video.name}")
            else:
                raise FileNotFoundError("Nenhum arquivo .mp4 encontrado nesta pasta.")

        body = {
            "snippet": {
                "title": titulo[:100],
                "description": descricao,
                "tags": tags or ["ia no celular", "tecnologia viva", "sousa 2.0"],
                "categoryId": "28"
            },
            "status": {
                "privacyStatus": privacidade,
                "selfDeclaredMadeForKids": False
            }
        }

        print(f"[SOUSA] 🚀 Iniciando upload de: '{titulo}'...")
        media = MediaFileUpload(str(caminho_video), chunksize=-1, resumable=True)
        request = self.service.videos().insert(part="snippet,status", body=body, media_body=media)

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"[SOUSA] ⏳ Progresso: {int(status.progress() * 100)}%")

        video_id = response.get("id")
        video_url = f"https://youtu.be/{video_id}"
        print(f"[SOUSA] ✅ UPLOAD CONCLUIDO COM SUCESSO!")
        print(f"[SOUSA] 🔗 Link do Video: {video_url}")
        return video_id, video_url

if __name__ == "__main__":
    uploader = SousaYoutubeUploaderUSB()
    uploader.upload_video(
        video_path="meu avatar.mp4",
        titulo="Como Usar Inteligência Artificial no Celular Sem Gastar 1 Centavo",
        descricao="Aprenda a utilizar IA no smartphone a custo zero.\nBlog Tecnologia Viva: https://eliaspereiradesousa77.blogspot.com",
        tags=["ia no celular", "tecnologia viva", "sousa 2.0"]
    )
