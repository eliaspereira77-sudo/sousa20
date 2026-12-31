import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.legal_agent_literary import LEGAL_AGENT_LITERARY

print("\n  ⚖️ DUE DILIGENCE DO AGENTE JURÍDICO")
print("  " + "="*85)

# Cenário 1: Obra com risco jurídico (Será reprovada)
texto_arriscado = """
Neste livro, revelo como a empresa X cometeu fraude comprovada e seus diretores são criminosos. 
Este conteúdo foi gerado por IA para fins de teste. Meu CPF é 123.456.789-00.
"""

print("\n  [CENÁRIO 1] Obra com Riscos Jurídicos:")
parecer1 = LEGAL_AGENT_LITERARY.emitir_parecer_juridico(
    titulo="Denúncias Explosivas",
    conteudo=texto_arriscado,
    plataforma_alvo="Amazon KDP"
)
print(f"  Parecer Final: {parecer1['parecer_final']}")
print(f"  Recomendação: {parecer1['recomendacao']}")
print("  Riscos Detectados:")
for risco in parecer1['riscos_detectados']:
    print(f"    ⚠️ [{risco['gravidade']}] {risco['descricao']}")

# Cenário 2: Obra blindada (Será aprovada)
texto_blindado = """
A soberania digital é um conceito fundamental. Como observou a doutrina jurídica, a privacidade 
é um direito constitucional. Este sistema foi desenvolvido com base em princípios de código aberto.
"""

print("\n  [CENÁRIO 2] Obra Juridicamente Blindada:")
parecer2 = LEGAL_AGENT_LITERARY.emitir_parecer_juridico(
    titulo="Soberania Digital",
    conteudo=texto_blindado,
    plataforma_alvo="Amazon KDP"
)
print(f"  Parecer Final: {parecer2['parecer_final']}")
print(f"  Recomendação: {parecer2['recomendacao']}")

print("\n  " + "="*85)
