import functools, http.server, json, subprocess, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path(".").resolve()
TIMELINE = BASE / "timeline.json"
SAIDA_DIR = BASE / "03_CENAS_PRONTAS"
PORTA = 8765

def iniciar_servidor():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(BASE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORTA), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def obter_duracao_wav(wav: Path, fallback: float) -> float:
    if not wav.exists(): return fallback
    res = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(wav)], capture_output=True, text=True)
    try: return round(float(res.stdout.strip()), 3)
    except ValueError: return fallback

def renderizar_cena(page, cena: dict, fps: int):
    cid = cena["id"]
    out = SAIDA_DIR / f"{cid}.mp4"
    if out.exists(): print(f"[PULADO] {cid}.mp4 já existe."); return
    wav = BASE / cena.get("audio_arquivo", "")
    dur = obter_duracao_wav(wav, float(cena.get("duracao_seg", 12)))
    frames = max(1, int(dur * fps))
    page.goto(f"http://127.0.0.1:{PORTA}/cena_base.html?cena={cid}&render=1", wait_until="networkidle")
    page.wait_for_function("() => typeof window.seekFrame === 'function'")
    cmd = ["ffmpeg","-y","-f","image2pipe","-vcodec","png","-r",str(fps),"-i","-"]
    cmd += ["-i",str(wav),"-c:a","aac","-ar","48000","-ac","2","-shortest"] if wav.exists() else ["-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-c:a","aac","-shortest"]
    cmd += ["-c:v","libx264","-pix_fmt","yuv420p","-preset","veryfast","-crf","20","-r",str(fps),str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(frames):
        page.evaluate(f"window.seekFrame({f / fps:.4f})")
        proc.stdin.write(page.screenshot(type="png"))
    proc.stdin.close(); proc.wait()
    print(f"[OK] {cid}.mp4 ({dur}s)")

def main():
    SAIDA_DIR.mkdir(parents=True, exist_ok=True)
    dados = json.loads(TIMELINE.read_text(encoding="utf-8-sig"))
    fps = int(dados.get("fps", 30))
    server = iniciar_servidor()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="msedge", headless=True)
            page = browser.new_page(viewport={"width": 1080, "height": 1920})
            for cena in dados["cenas"]: renderizar_cena(page, cena, fps)
            browser.close()
    finally:
        server.shutdown()

if __name__ == "__main__": main()
