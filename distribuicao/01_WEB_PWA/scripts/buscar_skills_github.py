import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from utils.github_skill_hunter import GITHUB_HUNTER

print("")
print("  BUSCA INICIAL DE SKILLS NO GITHUB")
print("  " + "="*70)
print("")

# Busca por skills com keyword específica
print("  [1] Buscando skills de 'AI agent orchestration'...")
skills = GITHUB_HUNTER.buscar_skills(keyword="AI agent orchestration", max_results=5)

print(f"      ✅ {len(skills)} skills encontradas")
print("")

# Mostra top 5
print("  [2] Top 5 Skills Encontradas:")
for i, skill in enumerate(skills[:5], 1):
    print(f"      {i}. {skill['nome']}")
    print(f"         ⭐ Stars: {skill['stars']} | 🍴 Forks: {skill['forks']}")
    print(f"         📝 {skill['descricao'][:80]}...")
    print(f"         🔗 {skill['url']}")
    print(f"         🎯 Compatibilidade: {skill['compatibilidade']}")
    print(f"         💡 Sugestão: {skill['sugestao_integracao']}")
    print("")

# Estatísticas
print("  [3] Estatísticas da Busca:")
stats = GITHUB_HUNTER.obter_estatisticas()
print(f"      Total de skills: {stats['total_skills']}")
if 'por_compatibilidade' in stats:
    print(f"      Por compatibilidade:")
    for compat, count in stats['por_compatibilidade'].items():
        print(f"        • {compat}: {count}")

print("")
print("  " + "="*70)
print("  [OK] Busca inicial concluída.")
