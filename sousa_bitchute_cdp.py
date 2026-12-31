import os
import time
from playwright.sync_api import sync_playwright

CDP_URL = "http://127.0.0.1:9222"
BITCHUTE_UPLOAD_URL = "https://www.bitchute.com/upload/"


def publicar_no_bitchute(
    caminho_video: str,
    titulo: str,
    descricao: str,
    auto_publicar: bool = False,
):
    if not os.path.isfile(caminho_video):
        raise FileNotFoundError(f"Vídeo não encontrado: {caminho_video}")

    with sync_playwright() as p:
        print(f"[SOUSA BitChute CDP] Conectando ao Chrome em {CDP_URL}...")
        browser = p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        page = context.new_page()

        print("[SOUSA BitChute CDP] Abrindo página de upload do BitChute...")
        page.goto(BITCHUTE_UPLOAD_URL, wait_until="domcontentloaded", timeout=60000)

        input_arquivo = page.locator('input[type="file"]').first
        input_arquivo.wait_for(state="attached", timeout=30000)
        print(f"[SOUSA BitChute CDP] Enviando vídeo: {os.path.basename(caminho_video)}")
        input_arquivo.set_input_files(caminho_video)

        campo_titulo = page.locator('input[name="title"], input[placeholder*="Title"]').first
        campo_titulo.wait_for(state="visible", timeout=30000)
        campo_titulo.fill(titulo)

        campo_desc = page.locator('textarea[name="description"], textarea').first
        if campo_desc.is_visible():
            campo_desc.fill(descricao)

        print("[SOUSA BitChute CDP] Título e descrição preenchidos.")
        time.sleep(3)

        if auto_publicar:
            botao_publicar = page.locator(
                'button:has-text("Publish"), button:has-text("Proceed"), button[type="submit"]'
            ).last
            botao_publicar.wait_for(state="visible", timeout=30000)
            botao_publicar.click()
            print("[SOUSA BitChute CDP] Clique em Publicar executado!")
            time.sleep(5)
        else:
            print(
                "[SOUSA BitChute CDP] Vídeo, título e descrição prontos. "
                "Revise a categoria/capa e clique em Publicar (supervisão 0,01%)."
            )
