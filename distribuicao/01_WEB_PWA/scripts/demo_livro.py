import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.literary_scribe import LITERARY_SCRIBE

print("\n  📚 O AMANUENSE EM AÇÃO: TRANSFORMANDO VISÃO EM OBRA")
print("  " + "="*85)

# Visão do Fundador (exemplo)
visao_fundador = """
Quero escrever um livro sobre Soberania Digital na era da IA. 
A ideia central é que o indivíduo comum pode e deve construir seu próprio ecossistema 
tecnológico, livre das Big Techs, usando ferramentas de código aberto e inteligência artificial.
O livro deve ser prático, mas também filosófico, mostrando que soberania digital é uma extensão 
da soberania pessoal.
"""

resultado = LITERARY_SCRIBE.iniciar_novo_livro(
    titulo="Soberania Digital: O Guia Definitivo",
    tema="Soberania Tecnológica Pessoal na Era da IA",
    visao_fundador=visao_fundador,
    tipo_livro="livro_tecnico"
)

print(f"\n  📖 LIVRO INICIADO: '{resultado['mensagem']}'")
print(f"\n  📋 ESTRUTURA PLANEJADA:")
for i, secao in enumerate(resultado['estrutura'], 1):
    print(f"     {i}. {secao}")

print(f"\n  💡 {resultado['proximo_passo']}")
print("  " + "="*85)
