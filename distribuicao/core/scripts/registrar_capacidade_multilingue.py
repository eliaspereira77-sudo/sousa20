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

regra_multilingue = {
    'id': 'REGRA_035_CAPACIDADE_MULTILINGUE_E_SOBERANIA_LINGUISTICA',
    'descricao': 'O idioma nunca sera uma barreira para o ecossistema SOUSA 2.0. O sistema deve criar, traduzir, adaptar e operar nativamente em multiplos idiomas para maximizar o alcance global e a receita.',
    'pilares_da_expansao_linguistica': [
        '1. CRIACAO E ADAPTACAO, NAO APENAS TRADUCAO: O conteudo nao deve ser traduzido de forma robotica, mas adaptado culturalmente, mantendo a voz, a erudicao e a identidade do Fundador Elias Pereira de Sousa.',
        '2. MULTIPLICACAO DE ATIVOS: Um unico ativo (ex: um ebook ou curso) deve ser preparado para ser publicado simultaneamente em PT-BR, EN-US, ES, etc., multiplicando o ROI do tempo investido.',
        '3. CONSUMO GLOBAL DE CONHECIMENTO: O Agente Mentor e o Agente Estrategista devem ser capazes de ler, analisar e extrair estrategias de fontes em qualquer idioma, trazendo o melhor do mundo para o ecossistema.',
        '4. CUSTO ZERO NA TRADUCAO: Utilizar modelos locais (Ollama) ou APIs gratuitas de alta qualidade para traducao, mantendo a regra do Custo Zero Absoluto.'
    ],
    'atuacao_dos_agentes': [
        'Agente Produtor (Amanuense): Responsavel por gerar versoes multilingues dos textos, garantindo fluidez, correcao gramatical e manutencao do tom de voz soberano.',
        'Agente Estrategista: Identifica quais idiomas e mercados oferecem o maior potencial de retorno (ex: vender um ebook em Dolar na Amazon.com).',
        'Agente Juridico: Garante que as versoes traduzidas mantenham a conformidade legal e os termos de uso das plataformas internacionais.'
    ],
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_035_CAPACIDADE_MULTILINGUE_E_SOBERANIA_LINGUISTICA']
dna['regras_inquebraveis'].append(regra_multilingue)

# Atualiza a missao da identidade
dna.setdefault('identidade', {})
dna['identidade']['idiomas'] = 'Multilingue (PT-BR nativo, com capacidade de operacao e criacao em EN, ES e outros)'

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'SOBERANIA_LINGUISTICA_E_EXPANSAO_GLOBAL_ATIVAS'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_035 (Capacidade Multilingue) registrada com sucesso no DNA.')
print('   O SOUSA 2.0 agora e poliglota. O mundo e o nosso mercado.')
