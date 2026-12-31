import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.cascade_unified import CASCADE_UNIFIED

print("")
print("  TESTE DO SISTEMA UNIFICADO DE CASCATAS")
print("  " + "="*70)

# Teste 1: Listar cascatas
print("")
print("  [1] Cascatas Disponíveis:")
cascata = CASCADE_UNIFIED.listar_cascatas()
print(f"      • {cascata['cascata_apis']['nome']}: {len(cascata['cascata_apis']['niveis'])} níveis")
print(f"      • {cascata['cascata_marketplaces']['nome']}: {len(cascata['cascata_marketplaces']['niveis'])} níveis")

# Teste 2: Seleção automática de cascata
print("")
print("  [2] Seleção Automática de Cascata:")
tarefas_teste = [
    {"tipo": "gerar_roteiro_video", "complexidade": "complexa"},
    {"tipo": "criar_anuncio_shopee", "produto": {"valor": 150, "publico": "brasil"}},
    {"tipo": "analisar_tendencia", "complexidade": "media"},
    {"tipo": "vender_produto_premium", "produto": {"valor": 800, "publico": "premium"}}
]

for tarefa in tarefas_teste:
    cascata = CASCADE_UNIFIED.selecionar_cascata(tarefa)
    print(f"      Tarefa: {tarefa['tipo']}")
    print(f"      -> Cascata: {cascata['nome']}")

# Teste 3: Seleção de nível específico
print("")
print("  [3] Seleção de Nível Específico:")

# API
tarefa_api = {"tipo": "gerar_texto", "complexidade": "simples", "urgencia": "alta"}
nivel_api = CASCADE_UNIFIED.selecionar_nivel_api(tarefa_api)
print(f"      Tarefa API: {tarefa_api['tipo']} ({tarefa_api['complexidade']}, {tarefa_api['urgencia']})")
print(f"      -> Nível: {nivel_api['nome']}")

# Marketplace
tarefa_mkt = {"tipo": "vender", "produto": {"valor": 150, "publico": "brasil"}}
nivel_mkt = CASCADE_UNIFIED.selecionar_nivel_marketplace(tarefa_mkt)
print(f"      Tarefa Marketplace: {tarefa_mkt['tipo']} (R${tarefa_mkt['produto']['valor']}, {tarefa_mkt['produto']['publico']})")
print(f"      -> Nível: {nivel_mkt['nome']}")

# Teste 4: Execução unificada
print("")
print("  [4] Execução Unificada:")
tarefa_completa = {"tipo": "gerar_anuncio_mercado_livre", "produto": {"valor": 300, "publico": "geral"}}
resultado = CASCADE_UNIFIED.executar_tarefa_unificada(tarefa_completa)

print(f"      Tarefa: {resultado['tarefa']['tipo']}")
print(f"      Cascata: {resultado['cascata_usada']}")
print(f"      Nível: {resultado['nivel_selecionado']}")
print(f"      Status: {resultado['status']}")

# Teste 5: Estatísticas
print("")
print("  [5] Estatísticas do Sistema:")
stats = CASCADE_UNIFIED.obter_estatisticas()
print(f"      Total de execuções: {stats['total_execucoes']}")
if 'uso_por_cascata' in stats:
    print(f"      Uso por cascata:")
    for cascata, count in stats['uso_por_cascata'].items():
        print(f"        • {cascata}: {count}")
if 'uso_por_nivel' in stats:
    print(f"      Uso por nível:")
    for nivel, count in stats['uso_por_nivel'].items():
        print(f"        • {nivel}: {count}")

print("")
print("  " + "="*70)
print("  [OK] Sistema Unificado testado com sucesso.")
