import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont

ARQUIVO_AUDIO = "voz_mestre_elias.wav"
ARQUIVO_SAIDA = "shaka_de_virgem_shorts.mp4"
LARGURA, ALTURA = 1080, 1920

CENAS = [
    (0,  4,  "SHAKA NÃO FECHA OS OLHOS\nPARA MEDITAR!", "cena1.png"),
    (4,  16, "PRIVAÇÃO DA VISÃO =\nACÚMULO INFINITO DE COSMO", "cena2.png"),
    (16, 31, "TESOURO DO CÉU:\nDESTRÓI OS 6 SENTIDOS!", "cena3.png"),
    (31, 45, "3 CAVALEIROS DE OURO PRECISARAM\nDA EXCLAMAÇÃO DE ATENA!", "cena4.png"),
    (45, 56, "SHAKA OU SAGA: QUEM VENCE?\nCOMENTA AÍ!", "cena5.png")
]

if not os.path.exists(ARQUIVO_AUDIO):
    print(f"[ERRO] Áudio '{ARQUIVO_AUDIO}' não encontrado!")
    sys.exit(1)

cmd_dur = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", ARQUIVO_AUDIO]
duracao_audio = float(subprocess.run(cmd_dur, capture_output=True, text=True, check=True).stdout.strip())

with open("lista_cenas_shaka.txt", "w", encoding="utf-8") as f:
    for idx, (ini, fim, legenda, img_path) in enumerate(CENAS):
        dur = max(2.0, duracao_audio - ini) if (idx == len(CENAS) - 1 and duracao_audio > ini) else (fim - ini)
        if os.path.exists(img_path):
            img = Image.open(img_path).convert("RGB").resize((LARGURA, ALTURA))
        else:
            img = Image.new("RGB", (LARGURA, ALTURA), (18, 12, 28))
        draw = ImageDraw.Draw(img)
        draw.rectangle([(60, 480), (1020, 1440)], outline=(212, 175, 55), width=4)
        draw.rectangle([(60, 1320), (1020, 1660)], fill=(10, 8, 15), outline=(212, 175, 55), width=6)
        try:
            fonte = ImageFont.truetype("arialbd.ttf", 52)
            fonte_topo = ImageFont.truetype("arialbd.ttf", 44)
        except IOError:
            fonte = ImageFont.load_default()
            fonte_topo = fonte
        draw.text((200, 380), "OS CAVALEIROS DO ZODÍACO", font=fonte_topo, fill=(255, 215, 0))
        bbox = draw.multiline_textbbox((0, 0), legenda, font=fonte, align="center")
        x_txt = (LARGURA - (bbox[2] - bbox[0])) // 2
        y_txt = 1320 + (340 - (bbox[3] - bbox[1])) // 2
        draw.multiline_text((x_txt+3, y_txt+3), legenda, font=fonte, fill=(0, 0, 0), align="center")
        draw.multiline_text((x_txt, y_txt), legenda, font=fonte, fill=(255, 215, 0), align="center")
        quadro = f"frame_shaka_{idx}.png"
        img.save(quadro)
        f.write(f"file '{quadro}'\nduration {dur:.2f}\n")
    f.write(f"file 'frame_shaka_{len(CENAS)-1}.png'\n")

subprocess.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "lista_cenas_shaka.txt", "-i", ARQUIVO_AUDIO,
    "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0", "-crf", "21", "-pix_fmt", "yuv420p", "-r", "30",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", ARQUIVO_SAIDA
], check=True)
print("[OK] Vídeo do Shaka renderizado e alinhado com sucesso:", ARQUIVO_SAIDA)
