import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.api_cascade import API_CASCADE
from utils.cascade_optimizer import CASCADE_OPTIMIZER

print("")
print("  TESTE DA CASCATA DE APIs")
print("  " + "="*60)

# Teste 1: Listar níveis
print("")
print("  [1] Níveis da Cascata:")
for i, nivel in enumerate(API_CASCADE.listar_niveis(), 1):
    print(f"      Nível {i}: {nivel['nome']}")
    print(f"              Custo: {nivel['custo']} | Velocidade: {nivel['velocidade']}")

# Teste 2: Seleção inteligente de nível
print("")
print("  [2] Seleção Inteligente de Nível:")
tarefas_teste = [
    {"tipo": "pergunta_simples", "complexidade": "simples", "urgencia": "alta"},
    {"tipo": "analise_complexa", "complexidade": "complexa", "urgencia": "alta"},
    {"tipo": "gerar_relatorio", "complexidade": "media", "urgencia": "media"},
    {"tipo": "consulta_repetida", "complexidade": "simples", "urgencia": "baixa"}
]

for tarefa in tarefas_teste:
    nivel = API_CASCADE.selecionar_nivel(tarefa)
    print(f"      Tarefa: {tarefa['tipo']} ({tarefa['complexidade']}, {tarefa['urgencia']})")
    print(f"      -> Nível selecionado: {nivel['nome']}")

# Teste 3: Execução com fallback
print("")
print("  [3] Execução com Fallback Automático:")
tarefa_teste = {"tipo": "gerar_roteiro_video", "complexidade": "complexa", "urgencia": "alta"}
resultado = API_CASCADE.executar_cascata(tarefa_teste)

print(f"      Tarefa: {tarefa_teste['tipo']}")
print(f"      Status: {resultado['status']}")
print(f"      Nível inicial: {resultado['nivel_inicial']}")
print(f"      Nível final: {resultado.get('nivel_final', 'N/A')}")
print(f"      Tempo total: {resultado['tempo_total']}s")
print(f"      Tentativas: {len(resultado['tentativas'])}")

# Teste 4: Integração com otimizador
print("")
print("  [4] Integração Cascata + Otimizador:")
prompt = "Por favor, você poderia me ajudar a criar um roteiro magnético sobre soberania digital?"
resultado_completo = CASCADE_OPTIMIZER.executar_tarefa_otimizada(tarefa_teste, prompt)

print(f"      Prompt original: {prompt[:60]}...")
print(f"      Tokens estimados: {resultado_completo['prompt_otimizado']['tokens_estimados']}")
print(f"      Nível usado: {resultado_completo['resultado_cascata'].get('nivel_final', 'N/A')}")
print(f"      ROI: {resultado_completo['roi']['roi']} ({resultado_completo['roi']['classificacao']})")

# Teste 5: Estatísticas
print("")
print("  [5] Estatísticas da Cascata:")
stats = API_CASCADE.obter_estatisticas()
print(f"      Total de execuções: {stats['total_execucoes']}")
print(f"      Taxa de sucesso: {stats['taxa_sucesso']}%")
print(f"      Tempo médio: {stats['tempo_medio']}s")
if 'uso_por_nivel' in stats:
    print(f"      Uso por nível:")
    for nivel, count in stats['uso_por_nivel'].items():
        print(f"        • {nivel}: {count} execuções")

print("")
print("  " + "="*60)
print("  [OK] Cascata testada com sucesso.")
