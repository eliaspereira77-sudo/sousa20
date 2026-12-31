from utils.github_skill_hunter import GITHUB_HUNTER

print("\n🎯 SKILLS DE ALTA COMPATIBILIDADE:")
print("=" * 60)
skills_alta = GITHUB_HUNTER.filtrar_por_compatibilidade("ALTA")

if not skills_alta:
    print("Nenhuma skill de alta compatibilidade encontrada ainda.")
else:
    for i, s in enumerate(skills_alta, 1):
        print(f"{i}. {s['nome']} ({s['stars']} stars)")
        print(f"   💡 {s['sugestao_integracao']}")
        print("-" * 60)
