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

regra_inteligencia_ecommerce = {
    'id': 'REGRA_036_INTELIGENCIA_DE_MERCADO_E_REVERSAO_DE_IA_EM_ECOMMERCE',
    'descricao': 'O Agente Estrategista e o Agente AfiliadosPro devem, sob comando do SOUSA IA, estudar continuamente as IAs e ferramentas usadas por concorrentes em Afiliados e Dropshipping (Shopee, Mercado Livre), para realizar engenharia reversa ética e superá-las.',
    'objetivos_da_missao': [
        '1. MAPEAMENTO: Identificar quais IAs os top sellers usam para SEO de títulos, geração de descrições, tratamento de imagens e atendimento.',
        '2. ENGENHARIA REVERSA ÉTICA: Replicar as funcionalidades úteis dessas ferramentas usando o stack FOSS e Custo Zero do SOUSA 2.0 (Ollama, scripts Python, APIs gratuitas).',
        '3. SUPERACAO POR EXCELENCIA: Enquanto a massa usa IA para gerar spam, o SOUSA IA usará IA para gerar copy persuasiva, ética, com storytelling e que realmente converte.',
        '4. BLINDAGEM COMPLIANCE: O Agente Juridico deve vetar qualquer pratica de IA que viole os Termos de Servico da Shopee ou Mercado Livre (ex: reviews falsos, imagens de produtos que não condizem com a realidade, promessas enganosas).'
    ],
    'atuacao_dos_agentes': [
        'Agente Estrategista: Monitora tendencias de ferramentas de e-commerce e define o plano de contra-ataque.',
        'Agente AfiliadosPro: Executa a criacao de anuncios, roteiros e copys que superam os gerados por IAs genericas, focando em dor e solucao real.',
        'Agente Caçador de Skills: Busca no GitHub repositorios open-source que automatizam tarefas de e-commerce (ex: removedor de fundo de imagem, gerador de tags SEO).',
        'Agente Juridico: Garante que toda estrategia esteja em estrita conformidade com o CDC e os ToS das plataformas.'
    ],
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_036_INTELIGENCIA_DE_MERCADO_E_REVERSAO_DE_IA_EM_ECOMMERCE']
dna['regras_inquebraveis'].append(regra_inteligencia_ecommerce)

# Atualiza a missao da identidade
dna.setdefault('identidade', {})
dna['identidade']['vantagem_competitiva'] = 'Engenharia reversa etica e superacao de IAs genericas de e-commerce'

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'INTELIGENCIA_DE_MERCADO_ECOMMERCE_ATIVA'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_036 (Inteligencia de Mercado em E-commerce) registrada com sucesso no DNA.')
print('   O SOUSA IA agora comanda o estudo e a superacao das IAs usadas na Shopee e Mercado Livre.')
