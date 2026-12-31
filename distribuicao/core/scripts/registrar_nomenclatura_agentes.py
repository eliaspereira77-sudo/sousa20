import json
from pathlib import Path
from datetime import datetime

dna_path = Path('SOUSA_MEMORIA_DNA.json')
with open(dna_path, 'r', encoding='utf-8') as f:
    dna = json.load(f)

dna.setdefault('regras_inquebraveis', [])

regra_nomenclatura = {
    'id': 'REGRA_027_NOMENCLATURA_AGENTES',
    'descricao': 'Todos os componentes funcionais do SOUSA IA sao AGENTES. A palavra modulo esta obsoleta.',
    'terminologia_correta': {
        'AGENTE': 'Componente que executa acoes, toma decisoes ou processa dados (ex: Agente Juridico, Agente Produtor)',
        'UTILIDADE': 'Ferramentas tecnicas de infraestrutura usadas pelos agentes (ex: smart_environment, logger)',
        'PROIBIDO': 'Chamar qualquer componente de modulo - usar AGENTE ou UTILIDADE'
    },
    'prioridade': 'ALTA',
    'data_registro': datetime.now().isoformat()
}

dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_027_NOMENCLATURA_AGENTES']
dna['regras_inquebraveis'].append(regra_nomenclatura)

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_027 registrada: Terminologia AGENTES consolidada')
print('   • Componentes funcionais = AGENTES')
print('   • Ferramentas tecnicas = UTILIDADES')
print('   • Palavra modulo = OBSOLETA')
