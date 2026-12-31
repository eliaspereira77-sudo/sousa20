#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SOUSA 2.0 — SINCRONIZADOR OFICIAL DESKTOP <-> DRIVE
Pasta Oficial (Desktop): SOUSA_2.0_PRODUCAO (ID: 1PjHMdIVHUr5CNKcl1qgi5l8TIMzQTtRr)
Nota: Quando o Google Drive for Desktop ja sincroniza esta pasta em tempo real,
este script atua como backup incremental de metadados e auditoria.
"""

import os
import json
import mimetypes
import datetime
from pathlib import Path
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

DRIVE_FOLDER_ID = "1PjHMdIVHUr5CNKcl1qgi5l8TIMzQTtRr"
SCOPES = ["https://www.googleapis.com/auth/drive"]
IGNORAR = {".git", "__pycache__", "token_drive_sync.json", "token_youtube.json", "sync_audit.log"}


def autenticar(token_file: Path):
    if not token_file.exists():
        raise FileNotFoundError(f"Token nao encontrado: {token_file}")
    info = json.loads(token_file.read_text(encoding="utf-8"))
    creds = Credentials.from_authorized_user_info(info, SCOPES)
    return build("drive", "v3", credentials=creds)


def sincronizar_pasta(base_dir: Path | None = None):
    base_dir = Path(base_dir) if base_dir else Path.cwd()
    service = autenticar(base_dir / "token_drive_sync.json")
    res = service.files().list(
        q=f"'{DRIVE_FOLDER_ID}' in parents and trashed = false",
        pageSize=1000,
        fields="files(id, name, mimeType, modifiedTime)",
    ).execute()
    drive_map = {f["name"]: f for f in res.get("files", [])}
    criados = atualizados = 0

    for item in base_dir.iterdir():
        if not item.is_file() or item.name in IGNORAR or item.name.startswith("."):
            continue
        mtime_local = datetime.datetime.fromtimestamp(item.stat().st_mtime, tz=datetime.timezone.utc)
        mime = mimetypes.guess_type(str(item))[0] or "application/octet-stream"
        if item.name in drive_map:
            mtime_drive = datetime.datetime.fromisoformat(
                drive_map[item.name]["modifiedTime"].replace("Z", "+00:00")
            )
            if (mtime_local - mtime_drive).total_seconds() > 2:
                media = MediaFileUpload(str(item), mimetype=mime, resumable=True)
                service.files().update(fileId=drive_map[item.name]["id"], media_body=media).execute()
                atualizados += 1
        else:
            media = MediaFileUpload(str(item), mimetype=mime, resumable=True)
            service.files().create(
                body={"name": item.name, "parents": [DRIVE_FOLDER_ID]},
                media_body=media,
            ).execute()
            criados += 1

    print(f"Sincronizacao concluida: {criados} criados, {atualizados} atualizados.")


if __name__ == "__main__":
    sincronizar_pasta()
