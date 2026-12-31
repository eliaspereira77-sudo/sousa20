import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.crypto_excellence_engine import CRYPTO_EXCELLENCE

print("\n  📈 DEMONSTRAÇÃO: DE 'APOSTA DE GURU' À 'EXECUÇÃO INSTITUCIONAL'")
print("  " + "="*85)

# Ideia "Comum" (O que a massa faz)
ideia_comum = {
    "nome": "Comprar Meme Coin porque influencer falou",
    "descricao": "Entrar com 50% da banca em uma moeda nova sem stop-loss, esperando fazer 100x."
}

print("\n  📉 ESTRATÉGIA COMUM (Nível 'Aposta' - Risco de Ruína: 99%):")
print(f"     Nome: {ideia_comum['nome']}")
print(f"     Descrição: {ideia_comum['descricao']}")

# Elevando para Excelência
estrategia_excelente = CRYPTO_EXCELLENCE.elevar_estrategia_trading(ideia_comum)

print("\n  🏛️ ESTRATÉGIA ELEVADA (Nível 'Excelência Institucional' - Risco Controlado):")
print(f"     Status Final: {estrategia_excelente['status_final']}")

print("\n     🔧 APRIMORAMENTOS OPERACIONAIS:")
for i, apr in enumerate(estrategia_excelente['aprimoramentos_operacionais'], 1):
    print(f"       {i}. {apr}")

print("\n     🛡️ BLINDAGEM DE RISCO IMPLACÁVEL:")
for i, risco in enumerate(estrategia_excelente['blindagem_de_risco'], 1):
    print(f"       {i}. {risco}")

print("\n     ⚖️ CHECKLIST DE COMPLIANCE E BOAS PRÁTICAS:")
for item in estrategia_excelente['checklist_compliance'][:3]: # Mostrando os 3 primeiros para não poluir
    print(f"       ✅ [{item['categoria'].upper()}] {item['regra']}")

print("\n  " + "="*85)
print("  💡 CONCLUSÃO DO SISTEMA: A ideia original foi REJEITADA e substituída por um")
print("     protocolo de backtesting e gestão de risco antes de qualquer alocação de capital.")
print("  " + "="*85)
