import subprocess, os, sys
from pathlib import Path
from PIL import Image, ImageDraw

prod_dir = Path("producao_sousa")
prod_dir.mkdir(exist_ok=True)
img_dir = prod_dir / "imagens"
img_dir.mkdir(exist_ok=True)

print("[SOUSA] 🎨 Criando 4 telas em 1080p...")
cenas = [
    "TECNOLOGIA COM PE NO CHAO",
    "IA NO CELULAR A CUSTO ZERO",
    "AUTOMACAO DIRETO NO NAVEGADOR",
    "SOUSA 2.0: SOBERANIA DIGITAL"
]

imagens_relativas = []
for i, texto in enumerate(cenas, 1):
    img = Image.new("RGB", (1920, 1080), color=(10, 14, 23))
    draw = ImageDraw.Draw(img)
    draw.rectangle([40, 40, 1880, 1040], outline=(212, 175, 55), width=4)
    draw.text((100, 200), "SOUSA 2.0 // ESTEIRA AUTONOMA", fill=(212, 175, 55))
    draw.text((100, 500), texto, fill=(240, 240, 245))
    draw.text((100, 850), "Blog Tecnologia Viva: https://eliaspereiradesousa77.blogspot.com", fill=(140, 160, 190))
    nome_arquivo = f"cena_{i:02d}.jpg"
    img.save(img_dir / nome_arquivo, quality=95)
    imagens_relativas.append(f"imagens/{nome_arquivo}")

print("[SOUSA] 🎙️ Gerando narracao em audio...")
audio_wav = prod_dir / "narracao.wav"
ps_cmd = f"""
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SetOutputToWaveFile('{audio_wav.resolve()}')
$s.Speak('Voce nao precisa de computador caro para usar inteligencia artificial. Com um celular e a esteira certa voce roda tudo a custo zero direto no navegador.')
$s.Dispose()
"""
subprocess.run(["powershell", "-Command", ps_cmd], check=True)

print("[SOUSA] 🎬 Montando video no FFmpeg...")
concat_file = prod_dir / "concat.txt"
with open(concat_file, "w", encoding="utf-8") as f:
    for rel in imagens_relativas:
        f.write(f"file '{rel}'\nduration 4.5\n")
    f.write(f"file '{imagens_relativas[-1]}'\n")

cmd = [
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt",
    "-i", "narracao.wav", "-vf", "fps=30,format=yuv420p",
    "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k",
    "-t", "18", "video_real_sousa.mp4"
]
subprocess.run(cmd, cwd=str(prod_dir), check=True)

video_final = prod_dir / "video_real_sousa.mp4"
print(f"[SOUSA] ✅ VIDEO PRONTO COM SUCESSO! Tamanho: {video_final.stat().st_size} bytes")
subprocess.run(["powershell", "-Command", f"start '{video_final.resolve()}'"])
