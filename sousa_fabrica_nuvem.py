import os
import sys
import json
import asyncio
import argparse
import subprocess
import requests
import edge_tts

PASTA_SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
os.makedirs(PASTA_SAIDA, exist_ok=True)


def gerar_roteiro_gemini(inspiracao: str) -> dict:
    """Usa a API gratuita do Gemini para transformar a inspiração em roteiro narrado."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY não configurada nos GitHub Secrets.")

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash:generateContent?key={api_key}"
    )

    prompt = (
        "Você é o Agente Roteirista do SOUSA 2.0 (Padrão Crossover Nostalgia Anos 80).\n"
        f"Inspiração do Fundador: {inspiracao}\n\n"
        "Regras:\n"
        "- 100% aventura e nostalgia (sem política).\n"
        "- Abertura em conflito imediato nos primeiros 5 segundos.\n"
        "- Texto falado com cerca de 110 a 140 palavras (ideal para Shorts de 50-60s).\n"
        "- Responda APENAS em JSON válido com as chaves: "
        '"titulo", "legenda", "narracao".'
    )

    resp = requests.post(
        url,
        json={"contents": [{"parts": [{"text": prompt}]}]},
        timeout=60,
    )
    resp.raise_for_status()
    texto = resp.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    texto = texto.replace("```json", "").replace("```", "").strip()
    return json.loads(texto)


async def gerar_audio_edge(texto: str, caminho_mp3: str):
    """Gera narração limpa em português brasileiro (custo zero)."""
    comunicador = edge_tts.Communicate(texto, voice="pt-BR-AntonioNeural", rate="+5%")
    await comunicador.save(caminho_mp3)


def renderizar_video_ffmpeg(caminho_mp3: str, titulo: str, caminho_mp4: str):
    """Monta vídeo vertical 9:16 (1080x1920) com identidade Azul Soberano e Dourado."""
    titulo_limpo = titulo.replace(":", " -").replace("'", "")[:55]
    cmd = [
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", "color=c=0x0A1642:s=1080x1920:r=30",
        "-i", caminho_mp3,
        "-vf", (
            f"drawtext=text='{titulo_limpo}':fontcolor=0xFFD700:fontsize=54:"
            "x=(w-text_w)/2:y=(h-text_h)/2:box=1:boxcolor=0x000000@0.45:boxborderw=20"
        ),
        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        caminho_mp4,
    ]
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description="Fábrica Autônoma na Nuvem SOUSA 2.0")
    parser.add_argument("--inspiracao", required=True, help="Tema ou ideia do Fundador")
    args = parser.parse_args()

    print(f"[SOUSA NUVEM] Inspiração recebida: {args.inspiracao}")
    dados = gerar_roteiro_gemini(args.inspiracao)

    titulo = dados["titulo"]
    legenda = dados["legenda"]
    narracao = dados["narracao"]

    nome_base = "sousa_auto_video"
    caminho_mp3 = os.path.join(PASTA_SAIDA, f"{nome_base}.mp3")
    caminho_mp4 = os.path.join(PASTA_SAIDA, f"{nome_base}.mp4")
    caminho_txt = os.path.join(PASTA_SAIDA, f"{nome_base}.txt")

    print(f"[SOUSA NUVEM] Gerando narração para: {titulo}")
    asyncio.run(gerar_audio_edge(narracao, caminho_mp3))

    print("[SOUSA NUVEM] Renderizando vídeo vertical 9:16...")
    renderizar_video_ffmpeg(caminho_mp3, titulo, caminho_mp4)

    with open(caminho_txt, "w", encoding="utf-8") as f:
        f.write(f"{titulo}\n{legenda}\n")

    print(f"[SOUSA NUVEM] Concluído! Vídeo pronto em: {caminho_mp4}")


if __name__ == "__main__":
    main()
