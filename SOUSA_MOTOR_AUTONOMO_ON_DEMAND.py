import os
import sys
import json
import time
import urllib.request
import urllib.parse
import subprocess
import webbrowser
from pathlib import Path

try:
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from google.oauth2.credentials import Credentials
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "google-api-python-client", "google-auth-oauthlib"], check=True)
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from google.oauth2.credentials import Credentials

class SousaMotorAutonomo:
    def __init__(self, base_dir=None):
        self.base_dir = Path(base_dir) if base_dir else Path.cwd()
        self.output_dir = self.base_dir / "producao_sousa"
        self.output_dir.mkdir(exist_ok=True)
        self.images_dir = self.output_dir / "imagens"
        self.images_dir.mkdir(exist_ok=True)
        self.token_file = self.base_dir / "token_youtube.json"

    def gerar_imagens(self, prompts):
        print("\n[SOUSA_MOTOR] 🎨 [1/4] Gerando imagens cinematográficas 1080p (Pollinations.ai)...")
        imagens = []
        for i, prompt in enumerate(prompts, 1):
            filename = f"cena_{i:02d}.jpg"
            img_path = self.images_dir / filename
            encoded = urllib.parse.quote(f"{prompt}, 8k, cinematic lighting, photorealistic, tech dark, masterpiece")
            url = f"https://image.pollinations.ai/prompt/{encoded}?width=1920&height=1080&nologo=true"
            print(f"  • Gerando Cena {i:02d}...")
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=45) as resp, open(img_path, "wb") as f:
                    f.write(resp.read())
                imagens.append(img_path)
                print(f"    ✅ Cena {i:02d} concluída com sucesso.")
            except Exception as e:
                print(f"    ⚠️ Erro de rede na Cena {i:02d}: {e}")
                if imagens:
                    imagens.append(imagens[-1])
            time.sleep(1.5)
        return imagens

    def gerar_audio(self, texto, audio_path):
        print("\n[SOUSA_MOTOR] 🎙️ [2/4] Sintetizando locução neural em português do Brasil...")
        try:
            import edge_tts
        except ImportError:
            try:
                subprocess.run([sys.executable, "-m", "pip", "install", "edge-tts"], capture_output=True, check=True)
                import edge_tts
            except Exception:
                edge_tts = None

        if edge_tts:
            import asyncio
            async def _synthesize():
                communicate = edge_tts.Communicate(texto, "pt-BR-AntonioNeural")
                await communicate.save(str(audio_path))
            try:
                asyncio.run(_synthesize())
                print(f"  ✅ Locução neural gerada via Edge-TTS: {audio_path.name}")
                return True
            except Exception as e:
                print(f"  ⚠️ Edge-TTS oscilou: {e}")

        print("  • Acionando sintetizador nativo do Windows...")
        wav_fallback = audio_path.with_suffix(".wav")
        ps_cmd = f"""
Add-Type -AssemblyName System.Speech
$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
$speak.SetOutputToWaveFile('{str(wav_fallback)}')
$speak.Speak('{texto}')
$speak.Dispose()
"""
        try:
            subprocess.run(["powershell", "-Command", ps_cmd], check=True, capture_output=True)
            if wav_fallback.exists():
                subprocess.run(["ffmpeg", "-y", "-i", str(wav_fallback), "-c:a", "aac", "-b:a", "192k", str(audio_path)], capture_output=True)
                print(f"  ✅ Locução gerada via síntese nativa: {audio_path.name}")
                return True
        except Exception as e:
            print(f"  ⚠️ Fallback de síntese: {e}")
            return False

    def renderizar_video(self, imagens, audio_path, video_path):
        print("\n[SOUSA_MOTOR] 🎬 [3/4] Renderizando vídeo 1080p com FFmpeg...")
        probe_cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path)]
        try:
            res = subprocess.run(probe_cmd, capture_output=True, text=True, check=True)
            audio_duration = float(res.stdout.strip())
        except Exception:
            audio_duration = max(len(imagens) * 4.0, 15.0)

        dur_por_img = audio_duration / len(imagens)
        concat_file = self.output_dir / "concat_list.txt"
        with open(concat_file, "w", encoding="utf-8") as f:
            for img in imagens:
                clean_path = str(img).replace("\\", "/")
                f.write(f"file '{clean_path}'\n")
                f.write(f"duration {dur_por_img:.2f}\n")
            f.write(f"file '{str(imagens[-1]).replace(chr(92), '/')}'\n")

        ffmpeg_cmd = [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
            "-i", str(audio_path), "-vf", "fps=30,format=yuv420p",
            "-c:v", "libx264", "-preset", "medium", "-crf", "22",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(video_path)
        ]
        try:
            subprocess.run(ffmpeg_cmd, check=True, capture_output=True)
            print(f"  ✅ Vídeo compilado com sucesso: {video_path.name}")
            return True
        except Exception as e:
            print(f"  ❌ Erro FFmpeg: {e}")
            return False

    def publicar_youtube(self, video_path, titulo, descricao, tags):
        print("\n[SOUSA_MOTOR] 🚀 [4/4] Transmitindo para o YouTube (YouTube Data API v3)...")
        if not self.token_file.exists():
            print(f"  ❌ Token {self.token_file.name} não encontrado.")
            return None

        with open(self.token_file, "r", encoding="utf-8") as f:
            info = json.load(f)
        creds = Credentials.from_authorized_user_info(info)
        youtube = build("youtube", "v3", credentials=creds)

        body = {
            "snippet": {
                "title": titulo[:100],
                "description": descricao,
                "tags": tags,
                "categoryId": "28"
            },
            "status": {
                "privacyStatus": "unlisted",
                "selfDeclaredMadeForKids": False
            }
        }

        media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True)
        request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"  ⏳ Progresso de Envio: {int(status.progress() * 100)}%")

        video_id = response.get("id")
        video_url = f"https://youtu.be/{video_id}"
        studio_url = "https://studio.youtube.com/channel/videos"

        print("=" * 70)
        print("⚜️ SOUSA 2.0: PRODUÇÃO E PUBLICAÇÃO CONCLUÍDAS COM SUCESSO!")
        print(f"  🔗 Link do Vídeo no YouTube: {video_url}")
        print(f"  📊 Painel YouTube Studio: {studio_url}")
        print("=" * 70)

        webbrowser.open(video_url)
        webbrowser.open(studio_url)
        return video_url

    def executar(self):
        titulo = "Como Usar Inteligência Artificial no Celular Sem Gastar 1 Centavo"
        descricao = """Aprenda a utilizar inteligência artificial direto no smartphone a custo zero, com ferramentas gratuitas e sem precisar de computador.

Capítulos:
00:00 - Introdução: IA no celular
00:25 - O erro comum dos apps pesados
01:45 - Método de comando passo a passo
03:30 - Próximos passos e materiais gratuitos

Blog oficial Tecnologia Viva: https://eliaspereiradesousa77.blogspot.com"""

        tags = ["ia no celular", "inteligencia artificial gratuita", "tecnologia viva", "sousa 2.0", "elias pereira de sousa"]

        texto_locucao = "Você não precisa de um computador de última geração nem de assinaturas caras em dólar para colocar a inteligência artificial para trabalhar por você. Se você tem um smartphone na mão e acesso à internet, você já tem tudo o que precisa. O segredo da produtividade real é usar modelos otimizados direto no navegador. Eles processam tudo em servidores de alta velocidade e entregam o resultado instantaneamente, sem travar seu aparelho. Essa é a verdadeira tecnologia com pé no chão: sem rodeios, sem promessas milagrosas e direto ao ponto. O guia completo está no blog oficial Tecnologia Viva."

        prompts_cenas = [
            "modern smartphone displaying glowing futuristic ai assistant interface on screen, neon blue and gold ambient light, dark tech background",
            "close up of hands holding a smartphone, rapid digital workflow, lightweight cloud browser automation, cyberpunk clean aesthetic",
            "futuristic visual network of connected artificial intelligence nodes, high speed cloud computing, minimalist dark room",
            "technology with feet on the ground, golden crest SOUSA 2.0 logo holographic projection, clean modern studio background"
        ]

        imagens = self.gerar_imagens(prompts_cenas)
        audio_path = self.output_dir / "locucao_final.m4a"
        if not self.gerar_audio(texto_locucao, audio_path):
            audio_path = self.output_dir / "locucao_final.wav"

        video_path = self.output_dir / "video_gerado_sousa.mp4"
        if self.renderizar_video(imagens, audio_path, video_path):
            self.publicar_youtube(video_path, titulo, descricao, tags)

if __name__ == "__main__":
    motor = SousaMotorAutonomo()
    motor.executar()
