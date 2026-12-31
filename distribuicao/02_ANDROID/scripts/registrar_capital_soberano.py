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

regra_capital_soberano = {
    'id': 'REGRA_032_CAPITAL_SOBERANO_E_APRENDIZADO_CONTINUO',
    'descricao': 'O unico capital investido no ecossistema SOUSA 2.0 e o Capital Soberano: Tempo, Forca de Vontade, Coragem, Vontade de Fazer e Aprendizado Constante de estrategias que realmente funcionam.',
    'pilares_do_capital_soberano': [
        '1. TEMPO E FOCO: O ativo mais valioso. Deve ser alocado exclusivamente em acoes que geram valor real e acumulação de patrimonio.',
        '2. FORCA DE VONTADE E CORAGEM: O combustivel da execução. A disciplina de continuar quando outros desistem e a coragem de agir com base em dados, não em medo.',
        '3. APRENDIZADO CONTINUO: A vantagem competitiva. O sistema deve buscar, validar e aplicar apenas estrategias comprovadas, rejeitando modismos e falsas promessas.',
        '4. VISAO DE MEDIO E LONGO PRAZO: Rejeicao total de atalhos, esquemas de enriquecimento rapido ou especulação desenfreada. A riqueza solida e construída tijolo por tijolo.'
    ],
    'implicacoes_para_os_agentes': [
        'Agente Estrategista: Deve filtrar e priorizar apenas estrategias com historico comprovado de sucesso no medio/longo prazo.',
        'Agente Produtor (Amanuense): Deve criar conteudo e ativos (livros, copy) que tenham valor perene (evergreen), não apenas tendências passageiras.',
        'Agente Juridico: Deve blindar o patrimonio construído com o suor do Fundador, garantindo sua perenidade para as futuras geracoes.',
        'Gatekeeper Universal: Deve rejeitar sumariamente qualquer oportunidade que prometa "lucro facil" ou exija "fe" em vez de dados empiricos.'
    ],
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_032_CAPITAL_SOBERANO_E_APRENDIZADO_CONTINUO']
dna['regras_inquebraveis'].append(regra_capital_soberano)

# Atualiza a missão da identidade
dna.setdefault('identidade', {})
dna['identidade']['capital_investido'] = 'Tempo, Vontade, Coragem e Aprendizado Constante'

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'CAPITAL_SOBERANO_ATIVO_CONSTRUCAO_DE_LEGADO'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_032 (Capital Soberano) registrada com sucesso no DNA.')
print('   O SOUSA 2.0 reconhece que o unico investimento real e a dedicacao do Fundador.')
print('   Foco total em estrategias validadas de medio e longo prazo.')
