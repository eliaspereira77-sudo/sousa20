#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SOUSA 2.0 - AGENTE PORTABILIS (MODULO DE INGESTAO MULTIMODAL SSOT - STANDBY 2027)
Entradas: 1) Imagem/PDF (Caderno ou Impresso) | 2) Comando de Voz | 3) Texto
Governanca: Regra 0800 | Lei SSOT (<=350 linhas) | SOUSA_GUARDIAN (0,01% Humano)
"""

import os
import json
import base64
import hashlib
import urllib.request
from pathlib import Path
from datetime import datetime

STATUS_AGENTE = "STANDBY_2027"
SCHEMA_CAMPOS = [
    "turma", "disciplina", "data_aula",
    "conteudo", "metodologia", "avaliacao", "observacoes"
]

PROMPT_EXTRACAO_SSOT = """
Voce e o motor de extracao documental do Agente Portabilis (SOUSA 2.0).
Analise a entrada fornecida (foto/PDF de planejamento manuscrito ou impresso,
transcricao de voz ou texto) e extraia EXCLUSIVAMENTE o que estiver explicito.
REGRA ANTI-ALUCINACAO: Se algum campo nao constar no material, preencha com "".
Nunca invente datas, turmas ou conteudos. Se houver mais de um planejamento
no mesmo documento, retorne uma lista JSON com todos eles.

Formato JSON estrito:
{
  "planejamentos": [
    {
      "turma": "",
      "disciplina": "",
      "data_aula": "DD/MM/AAAA",
      "conteudo": "",
      "metodologia": "",
      "avaliacao": "",
      "observacoes": "",
      "confianca_leitura": "ALTA|MEDIA|BAIXA"
    }
  ]
}
""".strip()


def calcular_sha256(dados: bytes) -> str:
    return hashlib.sha256(dados).hexdigest()


def codificar_arquivo_base64(caminho: str) -> tuple[str, str, str]:
    p = Path(caminho)
    if not p.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {caminho}")
    raw = p.read_bytes()
    mime_map = {
        ".pdf": "application/pdf", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".png": "image/png", ".webp": "image/webp", ".ogg": "audio/ogg",
        ".mp3": "audio/mpeg", ".wav": "audio/wav", ".m4a": "audio/mp4"
    }
    return base64.b64encode(raw).decode("utf-8"), mime_map.get(p.suffix.lower(), "application/octet-stream"), calcular_sha256(raw)


def consultar_motor_0800(conteudo_usuario: list) -> dict:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise EnvironmentError("Defina GEMINI_API_KEY (Free Tier 0800) no ambiente.")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": PROMPT_EXTRACAO_SSOT}] + conteudo_usuario}],
        "generationConfig": {"temperature": 0.0, "responseMimeType": "application/json"}
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return json.loads(data["candidates"][0]["content"]["parts"][0]["text"])


def processar_entrada(modo: str, fonte: str) -> dict:
    modo = modo.lower().strip()
    if modo in ("imagem_pdf", "voz"):
        b64, mime, sha = codificar_arquivo_base64(fonte)
        partes = [{"inline_data": {"mime_type": mime, "data": b64}}]
    elif modo == "texto":
        sha = calcular_sha256(fonte.encode("utf-8"))
        partes = [{"text": f"TEXTO_PROFESSOR:\n{fonte}"}]
    else:
        raise ValueError("Modo invalido. Use: imagem_pdf, voz ou texto.")
    extraido = consultar_motor_0800(partes)
    return {
        "timestamp": datetime.now().isoformat(),
        "status_agente": STATUS_AGENTE,
        "modo_entrada": modo,
        "sha256_origem": sha,
        "status_guardian": "AGUARDANDO_CONFERENCIA_DOCENTE",
        "dados": extraido.get("planejamentos", [])
    }
