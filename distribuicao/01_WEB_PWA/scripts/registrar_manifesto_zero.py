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

regra_zero_ao_patrimonio = {
    'id': 'REGRA_031_MANIFESTO_DO_ZERO_AO_PATRIMONIO',
    'descricao': 'O ecossistema SOUSA 2.0 e a prova viva e incontestavel de que e possivel construir patrimonio financeiro solido comecando do ZERO ABSOLUTO (R$ 0,00 / $ 0,00).',
    'pilares_da_construcao': [
        '1. CAPITAL INTELECTUAL > CAPITAL FINANCEIRO: O ponto de partida e o conhecimento, a estrategia e a automacao, nao o dinheiro.',
        '2. CUSTO ZERO ABSOLUTO: Adesao estrita ao Guardiao do Custo Zero. Nenhum gasto e permitido ate que o proprio ecossistema gere receita organica.',
        '3. MERITOCRACIA E ESFORCO: A riqueza e subproduto da criacao de valor real, disciplina e execucao impecavel. Sem atalhos, sem esquemas.',
        '4. ESCALA DIGITAL INFINITA: Ativos digitais (codigo, conteudo, estrategias) tem custo marginal de reproducao zero, permitindo escala infinita a partir do zero.',
        '5. O LEGADO SOUSA: Provar que uma familia brasileira, com um computador, internet e forca de vontade, pode alcancar a soberania financeira total de forma 100% legal e etica.'
    ],
    'missao_do_sistema': 'Operar como a maquina de guerra financeira da Holding Familiar Sousa, transformando tempo e inteligencia em ativos tangiveis, comecando do zero e escalando ate a liberdade absoluta.',
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_031_MANIFESTO_DO_ZERO_AO_PATRIMONIO']
dna['regras_inquebraveis'].append(regra_zero_ao_patrimonio)

# Atualiza a missao da identidade
dna.setdefault('identidade', {})
dna['identidade']['prova_de_conceito'] = 'Construcao de Patrimonio a partir do Zero Absoluto'

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'MANIFESTO_ZERO_AO_PATRIMONIO_ATIVO_E_OPERANTE'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_031 (Manifesto do Zero ao Patrimonio) registrada com sucesso no DNA.')
print('   O SOUSA 2.0 e agora a prova viva da soberania financeira a partir do zero.')
