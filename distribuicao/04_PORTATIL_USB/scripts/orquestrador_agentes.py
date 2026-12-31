import json
import os

def listar_agentes():
    indice_path = os.path.join('agents', 'INDICE_MESTRE_AGENTES.json')
    if not os.path.exists(indice_path):
        print("❌ Índice Mestre não encontrado. Execute a consolidação primeiro.")
        return
    
    with open(indice_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("\n" + "="*60)
    print(f"  🦁 EXÉRCITO SOUSA 2.0 ({data['meta']['total_agentes']} Agentes Ativos)")
    print("="*60)
    
    for agente in data['agentes']:
        tipo_icon = "💰" if agente['tipo'] == "Receita" else "🛡️"
        print(f"  {tipo_icon} {agente['nome'].upper():25} | Status: {agente['status']}")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    listar_agentes()
