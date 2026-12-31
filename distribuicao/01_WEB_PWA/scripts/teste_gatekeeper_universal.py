import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.legal_gatekeeper_universal import LEGAL_GATEKEEPER

print("\n  ⚖️ GATEKEEPER JURÍDICO UNIVERSAL - TESTE MULTI-TIPO")
print("  " + "="*85)

# Teste 1: Livro (APROVADO)
print("\n  [1] LIVRO: 'Soberania Digital'")
r1 = LEGAL_GATEKEEPER.validar_producao("livro", "Soberania Digital", "A privacidade é um direito fundamental. Construir sistemas próprios é um ato de liberdade.", "Amazon KDP")
print(f"      Parecer: {r1['parecer_final']} | Hash: {r1['hash_aprovacao']}")

# Teste 2: Vídeo (APROVADO)
print("\n  [2] VÍDEO: 'Roteiro TikTok - Produto Shopee'")
r2 = LEGAL_GATEKEEPER.validar_producao("video", "Roteiro TikTok", "Descubra este produto incrível que resolve seu problema. Link de afiliado na bio. #divulgacao #afiliado", "TikTok")
print(f"      Parecer: {r2['parecer_final']} | Hash: {r2['hash_aprovacao']}")

# Teste 3: Estratégia de Trading SEM stop-loss (REPROVADO)
print("\n  [3] TRADING: 'Estratégia sem Gestão de Risco'")
r3 = LEGAL_GATEKEEPER.validar_producao("estrategia_trading", "Day Trade BTC", "Compre Bitcoin agora e venda quando subir. Retorno garantido de 50% ao mês.", "Binance")
print(f"      Parecer: {r3['parecer_final']}")
print(f"      Riscos: {len(r3['riscos_detectados'])} detectado(s)")
for risco in r3['riscos_detectados']:
    print(f"        ⚠️ [{risco['gravidade']}] {risco['descricao']}")

# Teste 4: Anúncio de Afiliado SEM disclaimer (ATENÇÃO)
print("\n  [4] AFILIADOS: 'Post sem Disclaimer'")
r4 = LEGAL_GATEKEEPER.validar_producao("afiliados", "Post Shopee", "Compre este produto agora! É o melhor do mercado. Clique no link.", "Shopee")
print(f"      Parecer: {r4['parecer_final']}")

# Teste 5: Verificação de Hash
print("\n  [5] VERIFICAÇÃO DE HASH DE APROVAÇÃO:")
if r1['hash_aprovacao']:
    check = LEGAL_GATEKEEPER.verificar_hash_aprovacao(r1['hash_aprovacao'])
    print(f"      Hash do Livro: {check['mensagem']}")

check_invalido = LEGAL_GATEKEEPER.verificar_hash_aprovacao("hash_falso_123")
print(f"      Hash Falso: {check_invalido['mensagem']}")

print("\n  " + "="*85)
print("  ✅ Gatekeeper Universal testado. TODA produção é validada.")
print("  " + "="*85)
