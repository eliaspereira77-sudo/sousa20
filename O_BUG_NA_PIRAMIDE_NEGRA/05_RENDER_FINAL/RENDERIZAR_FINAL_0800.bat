@echo off
cd /d "C:\Users\Dionisio Lima\OneDrive\?rea de Trabalho\SOUSA_2.0_PRODUCAO\O_BUG_NA_PIRAMIDE_NEGRA"
ffmpeg -y -f concat -safe 0 -i 04_CLIPES_I2V\lista_cenas.txt -i 03_AUDIO_TTS\trilha_mixada.wav -c:v libx264 -pix_fmt yuv420p -r 60 -s 1080x1920 -c:a aac -b:a 192k 05_RENDER_FINAL\O_BUG_NA_PIRAMIDE_NEGRA_FINAL.mp4
echo Render concluido!
pause