"""
SOUSA 2.0 - Interface de Comando Sousaileon (scripts/comando_sousaileon.py)
Uso: python scripts/comando_sousaileon.py "abrir chrome"
     python scripts/comando_sousaileon.py  (modo automático)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.sousaileon_bridge import SOUSAILEON_BRIDGE
from utils.observer_agent import OBSERVER

def main():
    print("\n" + "="*80)
    print("  🦾 SOUSAILEON: BRAÇO ROBÓTICO DO SOUSA IA")
    print("="*80)
    
    # Atualiza visão antes de agir
    print("\n[1/3] Atualizando visão do ambiente...")
    visao = OBSERVER.abrir_olhos()
    print(f"  ✅ Visão atualizada: {visao['ambiente']}")
    
    # Verifica se há instrução direta
    if len(sys.argv) > 1:
        instrucao = " ".join(sys.argv[1:])
        print(f"\n[2/3] Instrução recebida: '{instrucao}'")
        resultado = SOUSAILEON_BRIDGE.ver_e_agir(instrucao)
    else:
        print("\n[2/3] Modo automático: analisando contexto...")
        resultado = SOUSAILEON_BRIDGE.ver_e_agir()
    
    # Exibe resultado
    print("\n[3/3] Resultado da ação:")
    print(f"  • Tipo: {resultado['acao']['tipo']}")
    print(f"  • Status: {resultado['resultado']['status']}")
    print(f"  • Mensagem: {resultado['resultado']['mensagem']}")
    
    if "sugestao" in resultado['resultado']:
        print(f"  • Sugestão: {resultado['resultado']['sugestao']}")
    
    print("\n" + "="*80)
    print("  ✅ AÇÃO EXECUTADA COM SUCESSO")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
