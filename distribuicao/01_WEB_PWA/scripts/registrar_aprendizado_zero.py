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

regra_aprendizado_zero = {
    'id': 'REGRA_037_ABSORCAO_DE_CONHECIMENTO_A_CUSTO_ZERO',
    'descricao': 'O ecossistema SOUSA 2.0 deve absorver, dominar e aplicar qualquer aprendizado de mercado (estrategias de afiliados, dropshipping, IA) utilizando EXCLUSIVAMENTE recursos gratuitos, open-source e dados publicos.',
    'pilares_do_aprendizado_soberano': [
        '1. PROIBICAO DE CURSOS PAGOS: O conhecimento deve ser extraido de documentacoes oficiais, repositorios GitHub, papers academicos e analise direta de mercado, nunca de "gurus" ou infoprodutos caros.',
        '2. ENGENHARIA REVERSA DE DADOS PUBLICOS: Em vez de pagar por "spy tools", o sistema analisa manualmente ou via scripts free os anuncios mais vendidos da Shopee e Mercado Livre para entender SEO, copy e estrutura de imagens.',
        '3. STACK 100% FOSS: Qualquer ferramenta de IA necessaria (geracao de texto, remocao de fundo de imagem, traducao) deve ser executada localmente via Ollama ou via APIs com tiers gratuitos generosos.',
        '4. SINTETIZACAO PELO AGENTE MENTOR: O Agente Mentor e responsavel por digerir documentacoes tecnicas complexas e transforma-las em protocolos de acao simples e executaveis para o Agente AfiliadosPro.'
    ],
    'atuacao_dos_agentes': [
        'Agente Cacador de Skills: Varre o GitHub em busca de scripts Python gratuitos que automatizam tarefas de e-commerce (ex: otimizadores de SEO, organizadores de planilhas).',
        'Agente Estrategista: Mapeia os padroes dos top sellers nas plataformas e desenha contramedidas usando apenas recursos internos do SOUSA 2.0.',
        'Agente AfiliadosPro: Aplica o conhecimento absorvido para criar anuncios superiores, sem depender de geradores de texto pagos.',
        'Guardiao do Custo Zero: Bloqueia imediatamente qualquer tentativa de assinatura, compra de curso ou pagamento de API antes da receita propria.'
    ],
    'prioridade': 'SUPREMA_ABSOLUTA',
    'data_registro': datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna['regras_inquebraveis'] = [r for r in dna['regras_inquebraveis'] if r.get('id') != 'REGRA_037_ABSORCAO_DE_CONHECIMENTO_A_CUSTO_ZERO']
dna['regras_inquebraveis'].append(regra_aprendizado_zero)

dna.setdefault('arquitetura_foss', {})
dna['arquitetura_foss']['status'] = 'APRENDIZADO_SOBERANO_A_CUSTO_ZERO_ATIVO'

with open(dna_path, 'w', encoding='utf-8') as f:
    json.dump(dna, f, indent=4, ensure_ascii=False)

print('✅ REGRA_037 (Aprendizado a Custo Zero) registrada com sucesso no DNA.')
print('   O SOUSA 2.0 agora e proibido de gastar com conhecimento. Ele extrai, sintetiza e domina de graca.')
