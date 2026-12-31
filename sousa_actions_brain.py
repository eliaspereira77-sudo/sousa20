import os, json, time, requests

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
ALLOWED_CHAT = str(os.getenv("TELEGRAM_CHAT_ID", ""))
OR_KEY = os.getenv("OPENROUTER_API_KEY", "")
STATE_FILE = "SOUSA_NEEDS_YOU.json"

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"offset": 0, "pendencias_1_3_1": []}
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_state(data):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def ask_brain(prompt):
    if not OR_KEY:
        return "Elias, OPENROUTER_API_KEY ausente nos Secrets do GitHub."
    try:
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {OR_KEY}", "Content-Type": "application/json"},
            json={
                "model": "meta-llama/llama-3.3-70b-instruct:free",
                "messages": [
                    {"role": "system", "content": "Voce e SOUSA IA, cerebro do ecossistema SOUSA 2.0 do fundador Elias Pereira de Sousa. Responda em portugues brasileiro de forma direta."},
                    {"role": "user", "content": prompt}
                ]
            },
            timeout=25
        )
        return r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Erro no roteador 0800: {e}"

def send_tg(chat_id, text):
    requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", json={"chat_id": chat_id, "text": text[:4000]}, timeout=15)

def run_cycle():
    if not TG_TOKEN:
        print("TELEGRAM_TOKEN ausente.")
        return
    state = load_state()
    offset = state.get("offset", 0)
    res = requests.get(f"https://api.telegram.org/bot{TG_TOKEN}/getUpdates?timeout=5&offset={offset}", timeout=15).json()
    for item in res.get("result", []):
        state["offset"] = item["update_id"] + 1
        msg = item.get("message", {})
        chat_id = str(msg.get("chat", {}).get("id", ""))
        text = msg.get("text", "").strip()
        if ALLOWED_CHAT and chat_id != ALLOWED_CHAT:
            continue
        if text == "/status":
            send_tg(chat_id, f"SOUSAILEON GITHUB CLOUD ATIVO (0800).\nPendencias 1-3-1: {len(state['pendencias_1_3_1'])}")
        elif text.startswith("/fila "):
            state["pendencias_1_3_1"].append({"item": text[6:], "ts": time.strftime("%Y-%m-%d %H:%M")})
            send_tg(chat_id, "Registrado na fila 1-3-1 imutavel do GitHub, Elias.")
        elif text:
            send_tg(chat_id, ask_brain(text))
    save_state(state)

if __name__ == "__main__":
    run_cycle()
