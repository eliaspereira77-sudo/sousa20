import os, re, json, datetime, urllib.request
from pathlib import Path

CHAT_ID = 362096023
HANDLE = "@Eliaspereira77"

def localizar_token():
    if os.getenv("TELEGRAM_BOT_TOKEN"):
        return os.getenv("TELEGRAM_BOT_TOKEN").strip()
    for padrao in ["*.json", "*.js", "*.gs"]:
        for arq in Path.cwd().glob(padrao):
            try:
                txt = arq.read_text(encoding="utf-8", errors="ignore")
                m = re.search(r"([0-9]{8,12}:[A-Za-z0-9_-]{30,50})", txt)
                if m:
                    return m.group(1)
            except Exception:
                pass
    return None

token = localizar_token()
if not token:
    print("[SOUSA_TELEGRAM] Token nao encontrado nos arquivos da pasta local.")
else:
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    texto = (
        f"⚜️ <b>SOUSA 2.0 — TESTE DE CONEXÃO SUPERAGENT (BASE44 REA)</b>\n\n"
        f"✅ <b>Canal Telegram Sincronizado com Sucesso!</b>\n"
        f"• <b>Fundador:</b> Elias Pereira de Sousa ({HANDLE})\n"
        f"• <b>Chat ID Soberano:</b> <code>{CHAT_ID}</code>\n"
        f"• <b>Data/Hora:</b> {agora}\n"
        f"• <b>Módulos Ativos:</b> Agente ADS + Produtor + SOUSAILEON + Base44 Engine\n"
        f"• <b>Portal Oficial:</b> https://eliaspereiradesousa77.blogspot.com\n\n"
        f"<i>Envie /status, /sync ou /produzir [tema] para comandar a esteira.</i>"
    )
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({"chat_id": CHAT_ID, "text": texto, "parse_mode": "HTML"}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            if res.get("ok"):
                print(f"[SOUSA_TELEGRAM] ✅ MENSAGEM ENTREGUE NO SEU TELEGRAM! (Message ID: {res['result']['message_id']})")
            else:
                print(f"[SOUSA_TELEGRAM] Resposta da API: {res}")
    except Exception as e:
        print(f"[SOUSA_TELEGRAM] Erro ao conectar na API do Telegram: {e}")
