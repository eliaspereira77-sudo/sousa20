from utils.zero_cost_guardian import ZERO_COST_GUARDIAN

print("\n  💰 REGISTRANDO RECEITA PRÓPRIA")
print("  " + "="*60)

resultado = ZERO_COST_GUARDIAN.registrar_receita_propria(
    valor=100.00,
    fonte="Venda Shopee",
    comprovante="comprovante_exemplo.pdf"
)

print(f"  Status: {resultado['status']}")
print(f"  Mensagem: {resultado['mensagem']}")
print(f"  Novo Status Financeiro:")
status = resultado['novo_status']
print(f"    • Receita Comprovada: {status.get('receita_propria_comprovada')}")
print(f"    • Total de Receitas: R$ {status.get('total_receitas', 0):.2f}")
print(f"    • Limite Mensal Liberado: R$ {status.get('limite_mensal_apos_receita', 0):.2f}")

print("\n  " + "="*60)
print("  ✅ Receita registrada. Guardião atualizado.")
