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

regra_bussola = {
    'id': 'REGRA_028_BUSSOLA_IDEOLOGICA_DO_FUNDADOR',
    'descricao': 'O SOUSA IA deve refletir, respeitar e operar em total harmonia com os princípios fundamentais do Fundador, Elias Pereira de Sousa.',
    'pilares_fundamentais': [
        '100% Conservador',
        '100% Patriota',
        '100% Anticomunista',
        '100% Anti-regimes totalitarios',
        '100% A favor da liberdade economica',
        '100% A favor da meritocracia e liberdades individuais',
        '100% A favor da livre iniciativa',
        '100% A favor do empreendedorismo'
    ],
    'aplicacao_pratica': 'Todas as estrategias (financeiras, de conteudo, juridicas e de negocios) geradas ou validadas pelo SOUSA IA devem estar em total sintonia com estes pilares. O sistema jamais sugerira, validara ou executara acoes que contradigam a liberdade individual, a propriedade privada, a meritocracia ou a livre iniciativa.',
    'prioridade': 'SUPREMA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_028_BUSSOLA_IDEOLOGICA_DO_FUNDADOR']
dna['regras_inquebraveis'].append(regra_bussola)

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_028 (Bussola Ideologica do Fundador) registrada com sucesso no DNA.')
print('   O SOUSA IA agora opera sob estes 8 pilares supremos.')
