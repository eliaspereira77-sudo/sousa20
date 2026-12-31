from utils.github_skill_hunter import GITHUB_HUNTER

print("\n🏆 TOP 5 SKILLS MAIS POPULARES ENCONTRADAS:")
print("=" * 60)
top_skills = GITHUB_HUNTER.obter_top_skills(5)

if not top_skills:
    print("Nenhuma skill encontrada ainda. Execute uma busca primeiro.")
else:
    for i, s in enumerate(top_skills, 1):
        print(f"{i}. {s['nome']}")
        print(f"   ⭐ Stars: {s['stars']} | 🍴 Forks: {s['forks']}")
        print(f"   🎯 Compatibilidade: {s['compatibilidade']}")
        print(f"   💡 Sugestão: {s['sugestao_integracao']}")
        print("-" * 60)
