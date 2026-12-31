import os, sys, json, mimetypes
from pathlib import Path

try:
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
except ImportError:
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "google-api-python-client", "google-auth-oauthlib"], check=True)
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

DRIVE_FOLDER_ID = "1s8028KkJZvUhmbSpsSNhsJ4zv2DucHxc"
SCOPES = ["https://www.googleapis.com/auth/drive"]

base_dir = Path.cwd()
token_file = base_dir / "token_drive_sync.json"

candidatos = list(base_dir.glob("client_secret*.json"))
secret_file = candidatos[0] if candidatos else None

if not secret_file:
    print("[SOUSA_SYNC] ❌ Arquivo client_secret*.json nao encontrado na pasta.")
    sys.exit(1)

creds = None
if token_file.exists():
    try:
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)
    except Exception:
        pass

if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        print(f"[SOUSA_SYNC] 🔑 Autorizando acesso ao Drive com {secret_file.name}...")
        flow = InstalledAppFlow.from_client_secrets_file(str(secret_file), SCOPES)
        creds = flow.run_local_server(port=0)
    with open(token_file, "w", encoding="utf-8") as f:
        f.write(creds.to_json())

service = build("drive", "v3", credentials=creds)

print("=" * 65)
print("⚜️ SOUSA 2.0: SINCRONIZANDO COM O GOOGLE DRIVE")
print(f"📁 Pasta Alvo: SOUSA_2.0_PRODUCAO (ID: {DRIVE_FOLDER_ID})")
print("=" * 65)

# Lista arquivos existentes no Drive
q = f"'{DRIVE_FOLDER_ID}' in parents and trashed = false"
res = service.files().list(q=q, fields="files(id, name)").execute()
arquivos_drive = {f["name"]: f["id"] for f in res.get("files", [])}

ignorar = {".git", "__pycache__", "token_drive_sync.json", "token_youtube.json"}
enviados = 0

for item in base_dir.iterdir():
    if item.is_file() and item.name not in ignorar and not item.name.startswith("."):
        mime = mimetypes.guess_type(str(item))[0] or "application/octet-stream"
        print(f"[SOUSA_SYNC] ⬆️ Enviando: {item.name}...")
        media = MediaFileUpload(str(item), mimetype=mime, resumable=True)

        if item.name in arquivos_drive:
            service.files().update(fileId=arquivos_drive[item.name], media_body=media).execute()
            print(f"  ✅ Atualizado na nuvem.")
        else:
            meta = {"name": item.name, "parents": [DRIVE_FOLDER_ID]}
            service.files().create(body=meta, media_body=media).execute()
            print(f"  ✅ Criado no Drive.")
        enviados += 1

print("=" * 65)
print(f"[SOUSA_SYNC] 🎉 Sincronizacao finalizada! {enviados} arquivos espelhados na nuvem.")
print(f"🔗 Acesse: https://drive.google.com/drive/folders/{DRIVE_FOLDER_ID}")
print("=" * 65)
