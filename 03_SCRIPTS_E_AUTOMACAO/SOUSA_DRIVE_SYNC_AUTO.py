import os, sys, time, json, mimetypes, datetime
from pathlib import Path
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

DRIVE_FOLDER_ID = "1s8028KkJZvUhmbSpsSNhsJ4zv2DucHxc"
SCOPES = ["https://www.googleapis.com/auth/drive"]

base_dir = Path.cwd()
token_file = base_dir / "token_drive_sync.json"
log_dir = base_dir / "producao_sousa"
log_dir.mkdir(exist_ok=True)
audit_log = log_dir / "sync_audit.log"

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linha = f"[{ts}] {msg}"
    print(linha)
    try:
        with open(audit_log, "a", encoding="utf-8") as f:
            f.write(linha + "\n")
    except Exception:
        pass

def autenticar():
    if not token_file.exists():
        raise FileNotFoundError("Token token_drive_sync.json nao encontrado.")
    with open(token_file, "r", encoding="utf-8") as f:
        info = json.load(f)
    creds = Credentials.from_authorized_user_info(info, SCOPES)
    return build("drive", "v3", credentials=creds)

def sincronizar_incremental():
    service = autenticar()
    q = f"'{DRIVE_FOLDER_ID}' in parents and trashed = false"
    res = service.files().list(q=q, pageSize=1000, fields="files(id, name, modifiedTime)").execute()
    
    drive_map = {}
    for f in res.get("files", []):
        try:
            dt = datetime.datetime.fromisoformat(f["modifiedTime"].replace("Z", "+00:00"))
        except Exception:
            dt = None
        drive_map[f["name"]] = {"id": f["id"], "modified": dt}

    ignorar = {".git", "__pycache__", "token_drive_sync.json", "token_youtube.json", "sync_audit.log"}
    criados, atualizados, inalterados = 0, 0, 0

    for item in base_dir.iterdir():
        if item.is_file() and item.name not in ignorar and not item.name.startswith("."):
            mtime_local = datetime.datetime.fromtimestamp(item.stat().st_mtime, tz=datetime.timezone.utc)
            mime = mimetypes.guess_type(str(item))[0] or "application/octet-stream"

            if item.name in drive_map:
                info_drive = drive_map[item.name]
                mtime_drive = info_drive["modified"]
                if mtime_drive and (mtime_local - mtime_drive).total_seconds() > 2:
                    log(f"⬆️ Atualizando alterado: {item.name}")
                    media = MediaFileUpload(str(item), mimetype=mime, resumable=True)
                    service.files().update(fileId=info_drive["id"], media_body=media).execute()
                    atualizados += 1
                else:
                    inalterados += 1
            else:
                log(f"➕ Enviando novo: {item.name}")
                media = MediaFileUpload(str(item), mimetype=mime, resumable=True)
                meta = {"name": item.name, "parents": [DRIVE_FOLDER_ID]}
                service.files().create(body=meta, media_body=media).execute()
                criados += 1

    log(f"✅ Ciclo concluido: {criados} novos, {atualizados} atualizados, {inalterados} inalterados.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--loop":
        log("🚀 Watchdog SOUSA 2.0 ativo em segundo plano a cada 20 minutos.")
        while True:
            try:
                sincronizar_incremental()
            except Exception as e:
                log(f"⚠️ Erro no ciclo: {e}")
            time.sleep(1200) # 20 minutos
    else:
        sincronizar_incremental()
