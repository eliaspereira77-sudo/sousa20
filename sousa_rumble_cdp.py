import os
import time
from playwright.sync_api import sync_playwright

CDP_URL = "http://127.0.0.1:9222"
RUMBLE_UPLOAD_URL = "https://rumble.com/upload.php"


def publicar_no_rumble(
    caminho_video: str,
    titulo: str,
    descricao: str,
    auto_publicar: bool = False,
):
    if not os.path.isfile(caminho_video):
        raise FileNotFoundError(f"Vídeo não encontrado: {caminho_video}")

    with sync_playwright() as p:
        print(f"[SOUSA Rumble CDP] Conectando ao Chrome em {CDP_URL}...")
        browser = p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        page = context.new_page()

        print("[SOUSA Rumble CDP] Abrindo página de upload do Rumble...")
        page.goto(RUMBLE_UPLOAD_URL, wait_until="domcontentloaded", timeout=60000)

        input_arquivo = page.locator('input[type="file"]').first
        input_arquivo.wait_for(state="attached", timeout=30000)
        print(f"[SOUSA Rumble CDP] Enviando vídeo: {os.path.basename(caminho_video)}")
        input_arquivo.set_input_files(caminho_video)

        campo_titulo = page.locator('input[name="title"], #title').first
        campo_titulo.wait_for(state="visible", timeout=30000)
        campo_titulo.fill(titulo)

        campo_desc = page.locator('textarea[name="description"], #description').first
        if campo_desc.is_visible():
            campo_desc.fill(descricao)

        print("[SOUSA Rumble CDP] Título e descrição preenchidos.")
        time.sleep(3)

        if auto_publicar:
            botao_upload = page.locator('#submitForm, button:has-text("Upload")').first
            botao_upload.click()
            print("[SOUSA Rumble CDP] Avançou para etapa de licenciamento.")
        else:
            print(
                "[SOUSA Rumble CDP] Vídeo, título e descrição prontos. "
                "Revise a categoria/licença e finalize na tela (supervisão 0,01%)."
            )
