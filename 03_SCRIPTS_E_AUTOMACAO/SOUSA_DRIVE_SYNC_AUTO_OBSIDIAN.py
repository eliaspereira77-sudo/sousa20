import os
import sys
import time
import json
import mimetypes
import datetime
from pathlib import Path
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

DRIVE_ROOT_FOLDER_ID = "1s8028KkJZvUhmbSpsSNhsJ4zv2DucHxc"
SCOPES = ["https://www.googleapis.com/auth/drive"]

BASE_DIR = Path.cwd()
VAULT_DIR = Path(os.environ.get("SOUSA_OBSIDIAN_VAULT", Path.home() / ".sousa20" / "ai_brain" / "obsidian_vault"))
TOKEN_FILE = BASE_DIR / "token_drive_sync.json"
LOG_DIR = BASE_DIR / "producao_sousa"
LOG_DIR.mkdir(exist_ok=True)
AUDIT_LOG = LOG_DIR / "sync_audit.log"

IGNORAR_NOMES = {
    ".git",
    ".obsidian",
    ".trash",
    "__pycache__",
    "token_drive_sync.json",
    "token_youtube.json",
    "sync_audit.log",
}


def log(msg: str) -> None:
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linha = f"[{ts}] {msg}"
    print(linha)
    try:
        with open(AUDIT_LOG, "a", encoding="utf-8") as f:
            f.write(linha + "\n")
    except Exception:
        pass


def autenticar():
    if not TOKEN_FILE.exists():
        raise FileNotFoundError("Token token_drive_sync.json nao encontrado.")
    with open(TOKEN_FILE, "r", encoding="utf-8") as f:
        info = json.load(f)
    creds = Credentials.from_authorized_user_info(info, SCOPES)
    return build("drive", "v3", credentials=creds)


def listar_itens_pasta(service, parent_id: str) -> dict:
    q = f"'{parent_id}' in parents and trashed = false"
    res = service.files().list(
        q=q,
        pageSize=1000,
        fields="files(id, name, mimeType, modifiedTime)",
    ).execute()

    itens = {}
    for f in res.get("files", []):
        dt = None
        if f.get("modifiedTime"):
            try:
                dt = datetime.datetime.fromisoformat(f["modifiedTime"].replace("Z", "+00:00"))
            except Exception:
                dt = None
        itens[f["name"]] = {
            "id": f["id"],
            "mimeType": f.get("mimeType", ""),
            "modified": dt,
        }
    return itens


def obter_ou_criar_subpasta(service, parent_id: str, nome_pasta: str, cache_pastas: dict, stats: dict) -> str:
    chave = f"{parent_id}/{nome_pasta}"
    if chave in cache_pastas:
        return cache_pastas[chave]

    itens_pai = listar_itens_pasta(service, parent_id)
    existente = itens_pai.get(nome_pasta)
    if existente and existente["mimeType"] == "application/vnd.google-apps.folder":
        cache_pastas[chave] = existente["id"]
        return existente["id"]

    meta = {
        "name": nome_pasta,
        "mimeType": "application/vnd.google-apps.folder",
        "parents": [parent_id],
    }
    criada = service.files().create(body=meta, fields="id").execute()
    cache_pastas[chave] = criada["id"]
    stats["pastas_criadas"] += 1
    log(f"📁 Subpasta criada no Drive: {nome_pasta}")
    return criada["id"]


def sincronizar_pasta_recursiva(service, pasta_local: Path, drive_folder_id: str, cache_pastas: dict, stats: dict) -> None:
    itens_drive = listar_itens_pasta(service, drive_folder_id)

    for item in sorted(pasta_local.iterdir(), key=lambda p: p.name.lower()):
        if item.name in IGNORAR_NOMES or item.name.startswith("."):
            continue

        if item.is_dir():
            sub_drive_id = obter_ou_criar_subpasta(service, drive_folder_id, item.name, cache_pastas, stats)
            sincronizar_pasta_recursiva(service, item, sub_drive_id, cache_pastas, stats)

        elif item.is_file() and item.suffix.lower() == ".md":
            mtime_local = datetime.datetime.fromtimestamp(item.stat().st_mtime, tz=datetime.timezone.utc)
            mime = mimetypes.guess_type(str(item))[0] or "text/markdown"

            if item.name in itens_drive:
                info_drive = itens_drive[item.name]
                mtime_drive = info_drive["modified"]
                if mtime_drive and (mtime_local - mtime_drive).total_seconds() > 2:
                    log(f"⬆️ Atualizando nota: {item.relative_to(VAULT_DIR)}")
                    media = MediaFileUpload(str(item), mimetype=mime, resumable=True)
                    service.files().update(fileId=info_drive["id"], media_body=media).execute()
                    stats["atualizados"] += 1
                else:
                    stats["inalterados"] += 1
            else:
                log(f"➕ Enviando nova nota: {item.relative_to(VAULT_DIR)}")
                media = MediaFileUpload(str(item), mimetype=mime, resumable=True)
                meta = {"name": item.name, "parents": [drive_folder_id]}
                service.files().create(body=meta, media_body=media).execute()
                stats["criados"] += 1


def sincronizar_obsidian() -> None:
    if not VAULT_DIR.exists():
        VAULT_DIR.mkdir(parents=True, exist_ok=True)
        log(f"📂 Pasta obsidian_vault criada em: {VAULT_DIR}")

    service = autenticar()
    cache_pastas = {}
    stats = {"criados": 0, "atualizados": 0, "inalterados": 0, "pastas_criadas": 0}

    vault_drive_id = obter_ou_criar_subpasta(
        service, DRIVE_ROOT_FOLDER_ID, VAULT_DIR.name, cache_pastas, stats
    )
    sincronizar_pasta_recursiva(service, VAULT_DIR, vault_drive_id, cache_pastas, stats)

    log(
        f"✅ Ciclo Obsidian concluido: {stats['criados']} novas, "
        f"{stats['atualizados']} atualizadas, {stats['inalterados']} inalteradas, "
        f"{stats['pastas_criadas']} pastas criadas."
    )


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--loop":
        log("🚀 Watchdog Obsidian SOUSA 2.0 ativo em segundo plano a cada 20 minutos.")
        while True:
            try:
                sincronizar_obsidian()
            except Exception as e:
                log(f"⚠️ Erro no ciclo: {e}")
            time.sleep(1200)
    else:
        sincronizar_obsidian()