import json
from pathlib import Path
from datetime import datetime

dna_path = Path('SOUSA_MEMORIA_DNA.json')
try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

dna.setdefault('regras_inquebraveis', [])

regra_global = {
    'id': 'REGRA_034_EXPANSAO_GLOBAL_E_SOBERANIA_CAMBIAL',
    'descricao': 'As estrategias do ecossistema SOUSA 2.0 nao possuem limites geograficos nem de moedas. O mundo e o mercado, e a soberania financeira exige diversificacao cambial.',
    'pilares_da_expansao_global': [
        '1. MERCADO GLOBAL: Priorizar estrategias que permitam vender para o mundo inteiro (ex: Amazon KDP Global, afiliados internacionais, infoprodutos em dolar/euro).',
        '2. DIVERSIFICACAO CAMBIAL: Buscar ativamente a geracao de receita em moedas fortes (USD, EUR) para protecao contra a desvalorizacao de moedas locais.',
        '3. SOBERANIA CRIPTOGRAFICA: Utilizar criptomoedas e stablecoins como meio de troca, reserva de valor e transferencia de riqueza sem fronteiras, sempre com total compliance fiscal.',
        '4. INFRAESTRUTURA BORDERLESS: O sistema (Desktop, Nuvem GCP, Termux) e desenhado para ser operado de qualquer lugar do mundo, sem dependencia de um unico pais ou provedor.',
        '5. ARBITRAGEM GLOBAL: O Agente Estrategista deve identificar assimetrias de mercado entre diferentes paises e plataformas.'
    ],
    'atuacao_dos_agentes': [
        'Agente Estrategista: Mapeia nichos globais e plataformas internacionais de alta conversao.',
        'Agente Financeiro: Monitora taxas de cambio, carteiras cripto e otimiza a repatriacao ou reinvestimento de divisas.',
        'Agente Juridico: Garante compliance com tratados internacionais, declaracao de bens no exterior (se aplicavel) e regulamentacao cripto local.',
        'Agente Produtor (Amanuense): Prepara conteudo que possa ser traduzido ou adaptado para mercados internacionais.'
    ],
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_034_EXPANSAO_GLOBAL_E_SOBERANIA_CAMBIAL']
dna['regras_inquebraveis'].append(regra_global)

# Atualiza a missao da identidade
dna.setdefault('identidade', {})
dna['identidade']['alcance'] = 'Global, sem fronteiras geograficas ou cambiais'

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'EXPANSAO_GLOBAL_E_SOBERANIA_CAMBIAL_ATIVAS'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_034 (Expansao Global e Soberania Cambial) registrada com sucesso no DNA.')
print('   O SOUSA 2.0 agora opera com mentalidade global: ganhar em moeda forte, proteger em cripto, atuar sem fronteiras.')
