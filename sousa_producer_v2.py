import subprocess
import os
import json
import requests
import time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import io

class SousaProducerV2:
    def __init__(self):
        self.output_dir = Path("producao_sousa")
        self.output_dir.mkdir(exist_ok=True)
        self.images_dir = self.output_dir / "imagens"
        self.images_dir.mkdir(exist_ok=True)
        
        self.piper_path = Path.home() / "sousa20_tools" / "piper" / "piper.exe"
        self.voice_model = Path.home() / "sousa20_tools" / "piper" / "voice.onnx"
        self.pollinations_base = "https://image.pollinations.ai/prompt/"
    
    def gerar_imagem(self, prompt, filename, width=1920, height=1080):
        print(f"🎨 Gerando imagem: {filename}")
        encoded_prompt = requests.utils.quote(prompt)
        url = f"{self.pollinations_base}{encoded_prompt}?width={width}&height={height}&nologo=true"
        try:
            response = requests.get(url, timeout=60)
            if response.status_code == 200:
                img_path = self.images_dir / filename
                with open(img_path, 'wb') as f:
                    f.write(response.content)
                print(f"  ✅ Imagem salva: {img_path}")
                return img_path
            else:
                print(f"  ❌ Erro ao gerar imagem: {response.status_code}")
                return None
        except Exception as e:
            print(f"  ❌ Erro de conexão: {e}")
            return None
    
    def gerar_voz(self, texto, output_file):
        print(f"🎙️  Gerando voz: {output_file}")
        txt_file = self.output_dir / "temp_text.txt"
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write(texto)
        
        cmd = [str(self.piper_path), "--model", str(self.voice_model), "--output_file", str(output_file), "--file", str(txt_file)]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"  ✅ Áudio gerado: {output_file}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ❌ Erro ao gerar voz: {e}")
            print(f"     Detalhes: {e.stderr.decode('utf-8')}")
            return False
    
    def criar_video_com_imagens(self, imagens, audio_file, output_video):
        print(f"🎬 Montando vídeo final: {output_video}")
        cmd_duration = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(audio_file)]
        result = subprocess.run(cmd_duration, capture_output=True, text=True)
        audio_duration = float(result.stdout.strip())
        duration_per_image = audio_duration / len(imagens)
        
        concat_file = self.output_dir / "concat.txt"
        with open(concat_file, 'w') as f:
            for img in imagens:
                f.write(f"file '{img}'\n")
                f.write(f"duration {duration_per_image}\n")
            f.write(f"file '{imagens[-1]}'\n")
        
        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file), "-i", str(audio_file), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-c:a", "aac", "-b:a", "192k", "-shortest", str(output_video)]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"  ✅ Vídeo gerado: {output_video}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ❌ Erro ao gerar vídeo: {e}")
            print(f"     Detalhes: {e.stderr.decode('utf-8')}")
            return False
    
    def produzir_video_completo(self, roteiro, prompts_imagens):
        print("=" * 80)
        print("  🦁 SOUSA 2.0: AGENTE DE PRODUÇÃO SOBERANA V2")
        print("=" * 80)
        print("")
        print("[1/3] Gerando imagens via Pollinations.ai...")
        imagens = []
        for i, prompt in enumerate(prompts_imagens, 1):
            img_path = self.gerar_imagem(prompt, f"cena_{i:02d}.jpg")
            if img_path: imagens.append(img_path)
            time.sleep(2)
        
        if not imagens:
            print("  ❌ Nenhuma imagem foi gerada. Abortando.")
            return False
        print(f"  ✅ {len(imagens)} imagens geradas com sucesso.\n")
        
        print("[2/3] Gerando narração com Piper TTS...")
        audio_file = self.output_dir / "narracao.wav"
        if not self.gerar_voz(roteiro, audio_file): return False
        print("")
        
        print("[3/3] Montando vídeo final com FFmpeg...")
        video_file = self.output_dir / "video_final.mp4"
        if not self.criar_video_com_imagens(imagens, audio_file, video_file): return False
        
        print("\n" + "=" * 80)
        print("  🟢 PRODUÇÃO CONCLUÍDA COM SUCESSO")
        print("=" * 80)
        print(f"  📁 Vídeo final: {video_file}")
        print(f"  🎙️  Áudio: {audio_file}")
        print("=" * 80)
        return True

roteiro = """Todos os dias... você paga um imposto invisível. Não é cobrado em reais, nem em dólares. É cobrado em comportamento, em desejo... e em previsibilidade. Enquanto você acredita que está usando a tecnologia, a tecnologia está, na verdade, minerando você. Bem-vindo à era da hegemonia digital.

Os maiores conglomerados do mundo não vendem produtos. Eles vendem a ilusão de gratuidade, em troca do ativo mais valioso do século vinte e um: a sua atenção direcionada. Seus cliques, suas pausas na tela, suas hesitações. Tudo é registrado, quantificado e leiloado em milissegundos. Você não é o cliente. Você é a matéria-prima. E a assimetria de poder... nunca foi tão brutal.

Mas a maré está virando. A verdadeira riqueza moderna não está em acumular bens, mas em blindar a própria soberania. Recuperar o controle da sua atenção, dos seus dados e das suas finanças, não é paranoia. É a estratégia de sobrevivência mais inteligente que existe. Ferramentas de automação soberana, criptografia e conhecimento, não são luxos de tecnocratas. São os novos escudos do cidadão livre.

O jogo mudou. E aqueles que entendem as regras antes da manada, não apenas sobrevivem: eles ditam o ritmo. A pergunta não é se você vai participar do futuro digital. A pergunta é: você será a peça no tabuleiro... ou o jogador que move as peças?

Se você busca entender as engrenagens do mundo, e não apenas ser engrenagem, este é o seu lugar. Inscreva-se. A próxima análise... já está em produção."""

prompts_imagens = [
    "Cinematic extreme close-up of a human eye, the iris reflecting glowing green and blue digital code and massive server farm lights. Black and white photography with selective color on the digital reflection. Dramatic chiaroscuro lighting, Hans Zimmer documentary style, hyper-realistic, 8k resolution",
    "Abstract cinematic visualization of data flowing out of a modern smartphone, transforming into glowing golden particles that travel through fiber optic cables into a dark, massive, futuristic data center. High contrast, cyberpunk aesthetic, volumetric lighting, 8k",
    "A focused, calm professional working at a minimalist, highly organized modern desk with multiple sleek monitors displaying clean code and digital padlocks. Warm, hopeful golden hour lighting streaming through a large window. Cinematic, 8k",
    "A symbolic, minimalist wide shot of a futuristic but grounded smart city horizon at sunrise. Clean lines, glowing subtle technological networks connecting buildings, representing order and sovereignty. Majestic, cinematic lighting, 8k",
    "Minimalist, sleek dark background with a subtle, elegant glowing geometric lion logo emerging from the shadows. Soft ambient light, premium brand aesthetic, high-end tech commercial style, 8k resolution, perfectly centered"
]

if __name__ == "__main__":
    producer = SousaProducerV2()
    producer.produzir_video_completo(roteiro, prompts_imagens)
