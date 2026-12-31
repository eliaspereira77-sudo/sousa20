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

regra_holding = {
    'id': 'REGRA_030_DEFINICAO_HOLDING_FAMILIAR_SOUSA',
    'descricao': 'O ecossistema SOUSA 2.0 nao e apenas um projeto de software; e a espinha dorsal digital e operacional da HOLDING FAMILIAR SOUSA.',
    'identidade_corporativa': {
        'nome_oficial': 'Holding Familiar Sousa',
        'fundador_e_presidente': 'Elias Pereira de Sousa',
        'missao': 'Construcao, protecao e multiplicacao do patrimonio familiar de forma soberana, legal e multigeracional.',
        'valores': 'Meritocracia, liberdade economica, conservadorismo, patriotismo, etica absoluta e excelencia operacional.'
    },
    'implicacoes_operacionais': [
        '1. Todos os agentes operam sob a governanca da Holding Familiar Sousa.',
        '2. O Agente Financeiro deve priorizar eficiencia tributaria, protecao de ativos e fluxo de caixa positivo.',
        '3. O Agente Juridico deve blindar a propriedade intelectual e os ativos da familia contra qualquer risco.',
        '4. O Agente Estrategista deve pensar em horizontes de longo prazo (legado), nao apenas em ganhos de curto prazo.',
        '5. Toda receita gerada pelo ecossistema e considerada receita da Holding, destinada a fortalecer a soberania da familia Sousa.'
    ],
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_030_DEFINICAO_HOLDING_FAMILIAR_SOUSA']
dna['regras_inquebraveis'].append(regra_holding)

# Atualiza a identidade do sistema
dna.setdefault('identidade', {})
dna['identidade']['tipo_de_entidade'] = 'Holding Familiar Sousa'
dna['identidade']['fundador'] = 'Elias Pereira de Sousa'

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'HOLDING_FAMILIAR_SOUSA_OPERANTE_E_BLINDADA'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_030 (Holding Familiar Sousa) registrada com sucesso no DNA.')
print('   O ecossistema agora opera oficialmente como uma Holding Familiar.')
print('   Foco: Protecao patrimonial, legado e soberania da familia Sousa.')
