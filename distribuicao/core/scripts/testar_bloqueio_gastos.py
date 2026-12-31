import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.zero_cost_guardian import ZERO_COST_GUARDIAN

print("\n  💰 TESTE DO GUARDIÃO DO CUSTO ZERO")
print("  " + "="*70)

# Cenário 1: Serviço gratuito (permitido)
print("\n  [CENÁRIO 1] Serviço Gratuito (0800)")
resultado1 = ZERO_COST_GUARDIAN.validar_gasto("ollama_local", 0.00, "Inferência local")
print(f"  Permitido: {resultado1['permitido']}")
print(f"  Motivo: {resultado1['motivo']}")

# Cenário 2: Serviço pago (BLOQUEADO)
print("\n  [CENÁRIO 2] Serviço Pago (BLOQUEADO)")
resultado2 = ZERO_COST_GUARDIAN.validar_gasto("openai_api", 50.00, "GPT-4 para tarefa complexa")
print(f"  Permitido: {resultado2['permitido']}")
print(f"  Motivo: {resultado2['motivo']}")
print(f"  Alternativa Gratuita: {resultado2['alternativa_gratuita']}")

# Cenário 3: Outro serviço pago (BLOQUEADO)
print("\n  [CENÁRIO 3] Assinatura Adobe (BLOQUEADO)")
resultado3 = ZERO_COST_GUARDIAN.validar_gasto("adobe_premium", 99.90, "Edição de vídeo")
print(f"  Permitido: {resultado3['permitido']}")
print(f"  Motivo: {resultado3['motivo']}")
print(f"  Alternativa Gratuita: {resultado3['alternativa_gratuita']}")

# Status financeiro atual
print("\n  📊 STATUS FINANCEIRO ATUAL:")
status = ZERO_COST_GUARDIAN.obter_status_financeiro()
print(f"  Status Geral: {status['status_geral']}")
print(f"  Receita Própria: {'✅ SIM' if status['receita_propria_comprovada'] else '❌ NÃO'}")
print(f"  Total de Receitas: R$ {status['total_receitas']:.2f}")
print(f"  Tentativas de Gasto Bloqueadas: {status['tentativas_bloqueadas']}")
print(f"  Serviços Gratuitos Permitidos: {status['servicos_gratuitos_permitidos']}")

print("\n  " + "="*70)
print("  ✅ BLOQUEIO TOTAL ATIVO. Nada de gastos até receita própria.")
