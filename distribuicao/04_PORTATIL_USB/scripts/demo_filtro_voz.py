import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.literary_voice_filter import LITERARY_VOICE_FILTER

print("\n  🖋️ FILTRO DE VOZ AUTÊNTICA EM AÇÃO")
print("  " + "="*85)

# Texto com marcas de IA (antes)
texto_com_ia = """
A soberania digital é um conceito importante. Como modelo de linguagem, posso afirmar que 
é fundamental notar que a tecnologia deve servir ao indivíduo. É importante ressaltar que 
muitas pessoas não percebem o valor da privacidade. Em conclusão, a soberania digital é 
essencial para a liberdade moderna. Gerado por IA avançada.
"""

print("\n  📝 TEXTO ORIGINAL (com marcas de IA):")
print(f"     {texto_com_ia[:200]}...")

# Processa com filtro
resultado = LITERARY_VOICE_FILTER.processar_obra_completa(
    titulo="Soberania Digital",
    conteudo_bruto=texto_com_ia
)

print("\n  ✨ TEXTO FINAL (após filtro):")
print(f"     {resultado['conteudo_final'][:300]}...")

print("\n  📋 INFORMAÇÕES DA OBRA:")
print(f"     • Título: {resultado['titulo']}")
print(f"     • Autor: {resultado['autor']}")
print(f"     • Status: {resultado['status']}")
print(f"     • Sugestões: {len(resultado['sugestoes'])}")

print("\n  " + "="*85)
print("  ✅ Marcas de IA removidas. Autoria: Elias Pereira de Sousa")
print("  " + "="*85)
