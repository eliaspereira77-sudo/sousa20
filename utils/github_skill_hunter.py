"""
SOUSA 2.0 - GitHub Skill Hunter (utils/github_skill_hunter.py)
Função: Buscar, avaliar e sugerir skills FOSS do GitHub que se adaptem ao SOUSA 2.0.
Princípio: Soberania Digital, Custo Zero, Evolução Contínua.

O caçador busca por:
  • Repositórios FOSS (MIT, Apache, GPL)
  • Alta popularidade (stars, forks)
  • Compatibilidade com a arquitetura (Python, Node.js, MCP)
  • Potencial de integração com módulos existentes
"""
import json
import requests
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("GitHubSkillHunter")

class GitHubSkillHunter:
    def __init__(self):
        self.dna_path = Path("SOUSA_MEMORIA_DNA.json")
        self.skills_path = Path("data/github_skills_found.json")
        self.github_api = "https://api.github.com"
        self.status = "OPERANTE"
        
        # Keywords de busca baseadas nas capacidades do SOUSA 2.0
        self.keywords_busca = [
            "ai agent orchestration",
            "multi-agent system",
            "MCP protocol",
            "autonomous agents",
            "AI workflow automation",
            "LLM orchestration",
            "agent swarm",
            "AI task automation",
            "multiplatform content generator",
            "marketplace automation",
            "viral content analyzer",
            "video script generator"
        ]
        
        # Linguagens aceitas
        self.linguagens_aceitas = ["python", "javascript", "typescript", "go", "rust"]
        
        # Licenças FOSS aceitas
        self.licencas_aceitas = ["mit", "apache-2.0", "gpl-3.0", "bsd-3", "isc"]
        
        logger.info("GitHubSkillHunter inicializado. Pronto para caçar skills FOSS.")

    def buscar_skills(self, keyword=None, max_results=10):
        """
        Busca repositórios no GitHub baseado em keywords.
        """
        if keyword:
            keywords = [keyword]
        else:
            keywords = self.keywords_busca
        
        skills_encontradas = []
        
        for kw in keywords:
            logger.info(f"Buscando: {kw}")
            
            try:
                # Query para buscar repos com boa popularidade
                query = f"{kw} in:name,description,readme stars:>100 language:python"
                url = f"{self.github_api}/search/repositories"
                params = {
                    "q": query,
                    "sort": "stars",
                    "order": "desc",
                    "per_page": max_results
                }
                
                response = requests.get(url, params=params, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    repos = data.get("items", [])
                    
                    for repo in repos:
                        skill = self._avaliar_repositorio(repo)
                        if skill["compatibilidade"] == "ALTA":
                            skills_encontradas.append(skill)
                else:
                    logger.warning(f"Erro na busca: {response.status_code}")
                    
            except Exception as e:
                logger.error(f"Erro ao buscar '{kw}': {e}")
        
        # Remove duplicatas
        skills_unicas = {s["nome"]: s for s in skills_encontradas}.values()
        
        # Salva resultados
        self._salvar_skills(list(skills_unicas))
        
        return list(skills_unicas)

    def _avaliar_repositorio(self, repo):
        """
        Avalia se um repositório é compatível com o SOUSA 2.0.
        """
        nome = repo.get("name", "desconhecido")
        descricao = repo.get("description", "")
        stars = repo.get("stargazers_count", 0)
        forks = repo.get("forks_count", 0)
        linguagem = repo.get("language", "").lower()
        licenca = repo.get("license", {})
        licenca_nome = licenca.get("spdx_id", "").lower() if licenca else ""
        url = repo.get("html_url", "")
        
        # Calcula compatibilidade
        compatibilidade = self._calcular_compatibilidade(
            linguagem, licenca_nome, stars, descricao
        )
        
        # Sugere integração
        sugestao_integracao = self._sugerir_integracao(nome, descricao, linguagem)
        
        return {
            "nome": nome,
            "descricao": descricao,
            "url": url,
            "stars": stars,
            "forks": forks,
            "linguagem": linguagem,
            "licenca": licenca_nome,
            "compatibilidade": compatibilidade,
            "sugestao_integracao": sugestao_integracao,
            "data_busca": datetime.now().isoformat()
        }

    def _calcular_compatibilidade(self, linguagem, licenca, stars, descricao):
        """
        Calcula nível de compatibilidade com o SOUSA 2.0.
        """
        score = 0
        
        # Linguagem aceita (+30)
        if linguagem in self.linguagens_aceitas:
            score += 30
        
        # Licença FOSS (+30)
        if licenca in self.licencas_aceitas:
            score += 30
        
        # Popularidade (+20 se >500 stars)
        if stars > 500:
            score += 20
        elif stars > 100:
            score += 10
        
        # Keywords relevantes na descrição (+20)
        keywords_relevantes = ["agent", "orchestrat", "mcp", "automat", "ai", "llm"]
        if any(kw in descricao.lower() for kw in keywords_relevantes):
            score += 20
        
        # Classifica
        if score >= 80:
            return "ALTA"
        elif score >= 50:
            return "MEDIA"
        else:
            return "BAIXA"

    def _sugerir_integracao(self, nome, descricao, linguagem):
        """
        Sugere como integrar o módulo ao SOUSA 2.0.
        """
        desc_lower = descricao.lower()
        
        if "orchestrat" in desc_lower or "agent" in desc_lower:
            return "Integrar como novo agente no Orquestrador Principal"
        elif "mcp" in desc_lower:
            return "Conectar via Eixo Cardan ao protocolo MCP"
        elif "video" in desc_lower or "content" in desc_lower:
            return "Integrar ao Produtor Multiplataforma"
        elif "marketplace" in desc_lower or "ecommerce" in desc_lower:
            return "Integrar ao Produtor de Marketplace"
        elif "analy" in desc_lower or "viral" in desc_lower:
            return "Integrar ao Viral Analyzer"
        else:
            return "Avaliar manualmente para possível integração"

    def _salvar_skills(self, skills):
        """Salva skills encontradas."""
        self.skills_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Carrega existentes
        existentes = self._carregar_skills()
        
        # Atualiza com novas (evita duplicatas)
        existentes_dict = {s["nome"]: s for s in existentes}
        for skill in skills:
            existentes_dict[skill["nome"]] = skill
        
        # Salva
        with open(self.skills_path, 'w', encoding='utf-8') as f:
            json.dump(list(existentes_dict.values()), f, indent=4, ensure_ascii=False)

    def _carregar_skills(self):
        """Carrega skills encontradas."""
        try:
            if self.skills_path.exists():
                with open(self.skills_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return []

    def filtrar_por_compatibilidade(self, nivel="ALTA"):
        """
        Filtra skills por nível de compatibilidade.
        """
        skills = self._carregar_skills()
        return [s for s in skills if s.get("compatibilidade") == nivel]

    def obter_top_skills(self, max_results=5):
        """
        Retorna as top skills por popularidade (stars).
        """
        skills = self._carregar_skills()
        skills_ordenadas = sorted(skills, key=lambda x: x.get("stars", 0), reverse=True)
        return skills_ordenadas[:max_results]

    def obter_estatisticas(self):
        """Retorna estatísticas de skills encontradas."""
        skills = self._carregar_skills()
        
        if not skills:
            return {"total": 0, "mensagem": "Nenhuma skill encontrada ainda."}
        
        por_compatibilidade = {}
        for s in skills:
            compat = s.get("compatibilidade", "desconhecida")
            por_compatibilidade[compat] = por_compatibilidade.get(compat, 0) + 1
        
        por_linguagem = {}
        for s in skills:
            lang = s.get("linguagem", "desconhecida")
            por_linguagem[lang] = por_linguagem.get(lang, 0) + 1
        
        return {
            "total_skills": len(skills),
            "por_compatibilidade": por_compatibilidade,
            "por_linguagem": por_linguagem,
            "top_stars": max(s.get("stars", 0) for s in skills) if skills else 0
        }

GITHUB_HUNTER = GitHubSkillHunter()
