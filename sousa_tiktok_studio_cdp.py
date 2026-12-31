import os
import time
from playwright.sync_api import sync_playwright

CDP_URL = "http://127.0.0.1:9222"
TIKTOK_UPLOAD_URL = "https://www.tiktok.com/tiktokstudio/upload"


def publicar_no_tiktok_studio(
    caminho_video: str,
    legenda: str,
    auto_publicar: bool = False,
):
    if not os.path.isfile(caminho_video):
        raise FileNotFoundError(f"Vídeo não encontrado: {caminho_video}")

    with sync_playwright() as p:
        print(f"[SOUSA TikTok CDP] Conectando ao Chrome em {CDP_URL}...")
        browser = p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        page = context.new_page()

        print("[SOUSA TikTok CDP] Abrindo TikTok Studio...")
        page.goto(TIKTOK_UPLOAD_URL, wait_until="domcontentloaded", timeout=60000)

        input_arquivo = page.locator('input[type="file"]').first
        input_arquivo.wait_for(state="attached", timeout=30000)
        print(f"[SOUSA TikTok CDP] Enviando vídeo: {os.path.basename(caminho_video)}")
        input_arquivo.set_input_files(caminho_video)

        editor_legenda = page.locator('div[contenteditable="true"]').first
        editor_legenda.wait_for(state="visible", timeout=60000)
        time.sleep(2)

        editor_legenda.click()
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        time.sleep(0.5)
        page.keyboard.type(legenda, delay=25)
        print("[SOUSA TikTok CDP] Legenda preenchida.")
        time.sleep(5)

        if auto_publicar:
            botao_publicar = page.locator(
                'button:has-text("Publicar"), button:has-text("Post")'
            ).last
            botao_publicar.wait_for(state="visible", timeout=30000)
            botao_publicar.click()
            print("[SOUSA TikTok CDP] Clique em Publicar executado!")
            time.sleep(5)
        else:
            print("[SOUSA TikTok CDP] Pronto na tela (modo supervisão 0,01%).")
