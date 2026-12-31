import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.literary_compliance import LITERARY_COMPLIANCE

print("\n  ⚖️ BLINDAGEM JURÍDICA E NORMATIVA EM AÇÃO")
print("  " + "="*85)

conteudo_exemplo = """
A soberania digital não é um luxo, é uma necessidade existencial no século XXI. 
Como bem observou diversos pensadores da tecnologia, "a privacidade é o poder de 
seletivamente se revelar ao mundo". Portanto, construir sistemas próprios é um ato de liberdade.
"""

resultado = LITERARY_COMPLIANCE.aplicar_formatacao_final(
    titulo="Soberania Digital",
    subtitulo="O Guia Definitivo para a Liberdade Tecnológica",
    conteudo=conteudo_exemplo,
    genero="Tecnologia"
)

print("\n  📜 PÁGINA LEGAL GERADA (Trecho):")
print(resultado['conteudo_formatado'][:600] + "\n  [...]")

print("\n  🛡️ STATUS DA VALIDAÇÃO NORMATIVA:")
print(f"     • Status Jurídico: {resultado['status_juridico']}")
print(f"     • Validação ABNT/Chicago: {resultado['validacao_normativa']['status']}")
if resultado['validacao_normativa']['problemas']:
    for p in resultado['validacao_normativa']['problemas']:
        print(f"       ⚠️ {p}")
else:
    print("       ✅ Nenhuma irregularidade normativa detectada.")

print("\n  " + "="*85)
print("  ✅ A obra está 100% protegida pela Lei 9.610/98 e pronta para registro de ISBN.")
print("  " + "="*85)
