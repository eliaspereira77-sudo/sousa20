import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.empiricus_excellence_engine import EMPIRICUS_ENGINE

print("\n  🏛️ O CRIVO EMPÍRICUS: SEPARANDO O SINAL DO RUÍDO")
print("  " + "="*85)

# Ideia 1: Hype de Mercado (Será rejeitada)
print("\n  [TESTE 1] Aposta Hype (Ex: 'Nova Altcoin 100x garantida por influencer')")
resultado1 = EMPIRICUS_ENGINE.avaliar_estrategia(
    nome_estrategia="Altcoin 100x",
    descricao="Comprar agora porque está bombando no Twitter e vai subir muito.",
    potencial_retorno=100,
    risco_percebido=90
)
print(f"  Veredito: {resultado1['veredito_final']}")
print(f"  Recomendação: {resultado1['recomendacao']}")

# Ideia 2: Estratégia Sólida (Será aprovada)
print("\n  [TESTE 2] Estratégia Baseada em Dados (Ex: 'Arbitragem estatística em pares de cripto')")
resultado2 = EMPIRICUS_ENGINE.avaliar_estrategia(
    nome_estrategia="Arbitragem Estatística",
    descricao="Estratégia com backtest de 2 anos mostrando 65% de acerto, com dados históricos de mean reversion.",
    potencial_retorno=15,
    risco_percebido=5
)
print(f"  Veredito: {resultado2['veredito_final']}")
print(f"  Recomendação: {resultado2['recomendacao']}")
print("  " + "="*85)
