import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.sousaileon_bridge import SOUSAILEON_BRIDGE
from utils.observer_agent import OBSERVER

print("\n  📋 EXEMPLOS DE COMANDOS SOUSAILEON")
print("  " + "="*70)

# Atualiza visão
OBSERVER.abrir_olhos()

# Exemplo 1: Comando direto
print("\n  [1] Comando: 'abrir chrome'")
resultado = SOUSAILEON_BRIDGE.ver_e_agir("abrir chrome")
print(f"      Resultado: {resultado['resultado']['mensagem']}")

# Exemplo 2: Modo automático
print("\n  [2] Modo automático (sem instrução)")
resultado = SOUSAILEON_BRIDGE.ver_e_agir()
print(f"      Ação decidida: {resultado['acao']['tipo']}")
print(f"      Resultado: {resultado['resultado']['mensagem']}")

# Exemplo 3: Criar arquivo
print("\n  [3] Comando: 'criar arquivo teste_sousa.txt'")
resultado = SOUSAILEON_BRIDGE.ver_e_agir("criar arquivo teste_sousa.txt")
print(f"      Resultado: {resultado['resultado']['mensagem']}")

print("\n  " + "="*70)
print("  💡 Para usar no dia a dia:")
print("     python scripts\comando_sousaileon.py \"abrir chrome\"")
print("     python scripts\comando_sousaileon.py \"criar arquivo notas.txt\"")
print("     python scripts\comando_sousaileon.py  (modo automático)")
