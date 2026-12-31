import os
import subprocess
from pathlib import Path

print("\n" + "="*60)
print("  🤖 AGENTE ADS: INICIANDO PROCESSAMENTO DE ATIVOS")
print("="*60)

assets_dir = Path("assets/fundador")
output_dir = Path("frontend/assets")
output_dir.mkdir(parents=True, exist_ok=True)

# Verificar arquivos
icon_file = assets_dir / "icon_oficial.png"
avatar_file = assets_dir / "avatar_real.png" # ou .mp4 se preferir extrair do vídeo

print("\n🔍 Verificando ativos brutos...")
if icon_file.exists():
    print(f"   ✅ Ícone Oficial encontrado: {icon_file.name}")
else:
    print("   ⚠️  Ícone Oficial não encontrado. Coloque 'icon_oficial.png' em assets/fundador/")

if avatar_file.exists():
    print(f"   ✅ Avatar do Fundador encontrado: {avatar_file.name}")
    print("   ⏳ Processando remoção de fundo (IA Local - rembg)...")
    output_avatar = output_dir / "avatar_transparent.png"
    try:
        # Comando rembg (requer: pip install rembg)
        subprocess.run(["rembg", "i", str(avatar_file), str(output_avatar)], check=True, capture_output=True)
        print(f"   ✅ Avatar processado com sucesso! Salvo em: {output_avatar}")
    except Exception as e:
        print(f"   ⚠️  Erro ao processar avatar (verifique se 'rembg' está instalado): {e}")
else:
    print("   ⚠️  Avatar não encontrado. Coloque 'avatar_real.png' (ou .mp4) em assets/fundador/")

print("\n" + "="*60)
print("  🟢 AGENTE ADS: PROCESSAMENTO CONCLUÍDO")
print("  🟢 PRONTO PARA SINCRONIZAÇÃO COM A NUVEM E TERMUX")
print("="*60 + "\n")
