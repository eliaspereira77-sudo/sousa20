# OPENMONTAGE_RENDER_PRODUTOR.py - Lei SSOT | Studio Pro ISO 9001 | Regra 0800
import os, glob, hashlib, subprocess, shutil
from datetime import datetime

BASE_PROD = r"C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
PASTA_RAW = os.path.join(BASE_PROD, "MIDIA_ENTRADA", "PRODUTOR_RAW")
PASTA_OUT = os.path.join(BASE_PROD, "MIDIA_SAIDA", "PRODUTOR_FINAL")
PASTA_PROC = os.path.join(PASTA_RAW, "PROCESSADOS")
RECIBO = os.path.join(PASTA_OUT, "RECIBO_FINAL_SHA256.txt")

for d in (PASTA_RAW, PASTA_OUT, PASTA_PROC):
    os.makedirs(d, exist_ok=True)

def sha256_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()

def rodar(cmd):
    subprocess.run(cmd, check=True)

def main():
    cenas = sorted(glob.glob(os.path.join(PASTA_RAW, "CENA_*.mp4")))
    frames = sorted(glob.glob(os.path.join(PASTA_RAW, "FRAME_*.*")))
    vozes = sorted(glob.glob(os.path.join(PASTA_RAW, "VOZ_MESTRE_*.*")))
    trilhas = sorted(glob.glob(os.path.join(PASTA_RAW, "TRILHA_*.*")))

    if not cenas and not frames:
        print("[SOUSA 2.0] Nenhuma CENA_ ou FRAME_ pendente em PRODUTOR_RAW.")
        return

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    temp_dir = os.path.join(PASTA_OUT, f"_temp_{ts}")
    os.makedirs(temp_dir, exist_ok=True)

    lista_concat = os.path.join(temp_dir, "concat.txt")
    segmentos = []

    # 1. Normaliza cenas MP4 para 1920x1080 30fps H.264
    for idx, c in enumerate(cenas):
        seg = os.path.join(temp_dir, f"seg_v_{idx:03d}.mp4")
        rodar([
            "ffmpeg", "-y", "-i", c,
            "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-an", seg
        ])
        segmentos.append(seg)

    # 2. Converte imagens FRAME_ em clipes de 6 segundos (com zoom sutil)
    for idx, img in enumerate(frames):
        seg = os.path.join(temp_dir, f"seg_f_{idx:03d}.mp4")
        rodar([
            "ffmpeg", "-y", "-loop", "1", "-i", img, "-t", "6",
            "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-an", seg
        ])
        segmentos.append(seg)

    with open(lista_concat, "w", encoding="utf-8") as f:
        for s in segmentos:
            f.write(f"file '{s.replace(os.sep, '/')}'\n")

    video_mudo = os.path.join(temp_dir, "video_base.mp4")
    rodar(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lista_concat, "-c", "copy", video_mudo])

    # 3. Cadeia de Audio Studio Pro (ISO 9001): Zero ruido, zero chiado, -16 LUFS
    filtro_studio_pro = (
        "highpass=f=80,lowpass=f=14000,"
        "afftdn=nf=-25,"
        "compand=attacks=0.02:decays=0.25:points=-80/-80|-35/-35|-18/-14|0/-2,"
        "loudnorm=I=-16:TP=-1.5:LRA=11"
    )

    video_final = os.path.join(PASTA_OUT, f"MASTER_SOUSA_PRODUTOR_{ts}.mp4")

    if vozes and trilhas:
        voz_limpa = os.path.join(temp_dir, "voz_studio.wav")
        rodar(["ffmpeg", "-y", "-i", vozes[0], "-af", filtro_studio_pro, voz_limpa])
        rodar([
            "ffmpeg", "-y", "-i", video_mudo, "-i", voz_limpa, "-stream_loop", "-1", "-i", trilhas[0],
            "-filter_complex", "[2:a]volume=0.14[bg];[1:a][bg]amix=inputs=2:duration=first:dropout_transition=2[aout]",
            "-map", "0:v", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", video_final
        ])
    elif vozes:
        rodar([
            "ffmpeg", "-y", "-i", video_mudo, "-i", vozes[0],
            "-af", filtro_studio_pro,
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", video_final
        ])
    elif trilhas:
        rodar([
            "ffmpeg", "-y", "-i", video_mudo, "-stream_loop", "-1", "-i", trilhas[0],
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", video_final
        ])
    else:
        shutil.copy2(video_mudo, video_final)

    # 4. Arquiva brutos processados e emite Prova dos Noves + Prova Exata
    for arq in cenas + frames + vozes + trilhas:
        shutil.move(arq, os.path.join(PASTA_PROC, os.path.basename(arq)))

    shutil.rmtree(temp_dir, ignore_errors=True)
    h_final = sha256_arquivo(video_final)
    with open(RECIBO, "a", encoding="utf-8") as r:
        r.write(f"\n[{ts}] {os.path.basename(video_final)} | SHA256: {h_final}")

    print(f"[SUCESSO] Video Masterizado gerado: {video_final}")
    print(f"[PROVA EXATA] SHA-256: {h_final}")

if __name__ == "__main__":
    main()
