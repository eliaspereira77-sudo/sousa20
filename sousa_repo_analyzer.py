import urllib.request
import urllib.error
import json
import re
import base64
from pathlib import Path
from datetime import datetime

class SousaRepoAnalyzer:
    def __init__(self):
        self.base_dir = Path.cwd()
        self.dna_path = self.base_dir / "SOUSA_MEMORIA_DNA.json"
        self.reports_dir = self.base_dir / "artifacts" / "repos"
        self.reports_dir.mkdir(parents=True, exist_ok=True)
        self.headers = {
            'User-Agent': 'SOUSA-IA-2.0-Repo-Analyzer/1.0',
            'Accept': 'application/vnd.github.v3+json'
        }

    def _api_get(self, url):
        """Faz requisição GET à API do GitHub (pública, sem token)."""
        try:
            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                return json.loads(response.read().decode())
        except urllib.error.HTTPError as e:
            if e.code == 403:
                return {"erro": "Limite de requisições da API do GitHub atingido. Aguarde 60 segundos."}
            return {"erro": f"HTTP {e.code}: {e.reason}"}
        except Exception as e:
            return {"erro": str(e)}

    def parse_github_url(self, url):
        """Extrai owner e repo de uma URL do GitHub."""
        # Aceita formatos:
        # https://github.com/owner/repo
        # https://github.com/owner/repo/
        # https://github.com/owner/repo/tree/main/path
        # github.com/owner/repo
        url = url.strip().rstrip('/')
        match = re.search(r'github\.com/([^/]+)/([^/]+?)(?:\.git)?(?:/|$)', url)
        if match:
            return match.group(1), match.group(2)
        return None, None

    def extrair_metadados(self, owner, repo):
        """Extrai metadados do repositório via API."""
        print(f"  🔍 Extraindo metadados de {owner}/{repo}...")
        data = self._api_get(f"https://api.github.com/repos/{owner}/{repo}")
        
        if "erro" in data:
            return data
            
        return {
            "nome": data.get("name", repo),
            "nome_completo": data.get("full_name", f"{owner}/{repo}"),
            "descricao": data.get("description", "Sem descrição"),
            "estrelas": data.get("stargazers_count", 0),
            "forks": data.get("forks_count", 0),
            "linguagem_principal": data.get("language", "Desconhecida"),
            "licenca": data.get("license", {}).get("spdx_id", "Não especificada") if data.get("license") else "Não especificada",
            "data_criacao": data.get("created_at", ""),
            "ultima_atualizacao": data.get("updated_at", ""),
            "topicos": data.get("topics", []),
            "tamanho_kb": data.get("size", 0),
            "url": data.get("html_url", "")
        }

    def extrair_readme(self, owner, repo):
        """Extrai o README.md do repositório."""
        print(f"  📄 Extraindo README...")
        data = self._api_get(f"https://api.github.com/repos/{owner}/{repo}/readme")
        
        if "erro" in data:
            return "README não disponível."
            
        try:
            content_b64 = data.get("content", "")
            # Remove quebras de linha do base64
            content_b64 = content_b64.replace("\n", "")
            content = base64.b64decode(content_b64).decode('utf-8', errors='ignore')
            # Limita a 3000 caracteres para análise
            if len(content) > 3000:
                content = content[:3000] + "\n\n[... README truncado para análise ...]"
            return content
        except Exception:
            return "Falha ao decodificar README."

    def extrair_arvore_arquivos(self, owner, repo, branch="main"):
        """Extrai a estrutura de arquivos do repositório."""
        print(f"  🌳 Extraindo estrutura de arquivos...")
        data = self._api_get(f"https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1")
        
        if "erro" in data:
            # Tenta branch 'master'
            data = self._api_get(f"https://api.github.com/repos/{owner}/{repo}/git/trees/master?recursive=1")
            if "erro" in data:
                return []
        
        arquivos = []
        for item in data.get("tree", []):
            if item.get("type") == "blob":
                path = item.get("path", "")
                size = item.get("size", 0)
                # Filtra arquivos relevantes (ignora binários grandes, node_modules, etc.)
                ignorar = ['node_modules/', '.git/', 'vendor/', '__pycache__/', '.min.', '.lock', 'package-lock']
                if not any(ign in path for ign in ignorar) and size < 100000:
                    arquivos.append({"path": path, "size": size})
        
        return arquivos[:100]  # Limita a 100 arquivos

    def extrair_arquivo_chave(self, owner, repo, filepath):
        """Extrai o conteúdo de um arquivo específico."""
        data = self._api_get(f"https://api.github.com/repos/{owner}/{repo}/contents/{filepath}")
        if "erro" in data:
            return None
        try:
            content_b64 = data.get("content", "").replace("\n", "")
            content = base64.b64decode(content_b64).decode('utf-8', errors='ignore')
            return content[:2000]  # Limita para análise
        except:
            return None

    def analisar_sincronicidade(self, metadados, readme, arquivos):
        """Analisa como o repositório se alinha com o DNA do SOUSA 2.0."""
        print(f"  🧬 Analisando sincronicidade com o ecossistema SOUSA 2.0...")
        
        # Carrega DNA para comparação
        try:
            with open(self.dna_path, 'r', encoding='utf-8-sig') as f:
                dna = json.load(f)
        except:
            dna = {}
        
        texto_completo = f"{metadados.get('descricao', '')} {readme}".lower()
        
        # Palavras-chave de alinhamento com o DNA SOUSA 2.0
        criterios = {
            "automacao": {"keywords": ["automat", "workflow", "pipeline", "orchestrat", "agent"], "score": 0},
            "open_source": {"keywords": ["open source", "open-source", "mit", "apache", "gpl", "free", "gratuit"], "score": 0},
            "ia_e_llm": {"keywords": ["llm", "ai", "gpt", "gemini", "claude", "model", "inference", "prompt"], "score": 0},
            "desenvolvimento": {"keywords": ["python", "javascript", "typescript", "api", "cli", "sdk", "framework"], "score": 0},
            "seguranca": {"keywords": ["security", "encrypt", "auth", "token", "privacy", "sovereign"], "score": 0},
            "dados_e_analise": {"keywords": ["data", "analytics", "scraping", "extract", "monitor", "sensor"], "score": 0}
        }
        
        for criterio, dados in criterios.items():
            for kw in dados["keywords"]:
                if kw in texto_completo:
                    dados["score"] += 1
        
        # Calcula score total (0-100)
        max_score = sum(len(d["keywords"]) for d in criterios.values())
        total_score = sum(d["score"] for d in criterios.values())
        indice_sincronicidade = min(100, int((total_score / max_score) * 100 * 2.5))  # Amplifica para escala útil
        
        # Determina veredito
        if indice_sincronicidade >= 70:
            veredito = "ALTA SINCRONICIDADE - Recomendação: Absorver e adaptar imediatamente"
        elif indice_sincronicidade >= 40:
            veredito = "SINCRONICIDADE MODERADA - Recomendação: Extrair módulos específicos"
        else:
            veredito = "BAIXA SINCRONICIDADE - Recomendação: Monitorar, não integrar agora"
        
        return {
            "indice": indice_sincronicidade,
            "veredito": veredito,
            "criterios": {k: v["score"] for k, v in criterios.items()},
            "linguagem_compativel": metadados.get("linguagem_principal", "").lower() in ["python", "javascript", "typescript", "shell"],
            "licenca_compativel": metadados.get("licenca", "").upper() in ["MIT", "APACHE-2.0", "BSD-2-CLAUSE", "BSD-3-CLAUSE", "ISC", "UNLICENSE"]
        }

    def gerar_relatorio(self, url):
        """Gera relatório completo de análise do repositório."""
        print("\n" + "="*80)
        print("  🦁 SOUSA 2.0: ANÁLISE DE REPOSITÓRIO EXTERNO")
        print("="*80)
        print(f"  🔗 URL: {url}")
        print()
        
        owner, repo = self.parse_github_url(url)
        if not owner or not repo:
            print("  ❌ URL inválida. Formato esperado: https://github.com/owner/repo")
            return None
        
        # 1. Metadados
        metadados = self.extrair_metadados(owner, repo)
        if "erro" in metadados:
            print(f"  ❌ Erro: {metadados['erro']}")
            return None
        
        print(f"  ✅ Repositório: {metadados['nome_completo']}")
        print(f"  ⭐ Estrelas: {metadados['estrelas']} | 🍴 Forks: {metadados['forks']}")
        print(f"  💻 Linguagem: {metadados['linguagem_principal']} | 📜 Licença: {metadados['licenca']}")
        print()
        
        # 2. README
        readme = self.extrair_readme(owner, repo)
        
        # 3. Estrutura de arquivos
        arquivos = self.extrair_arvore_arquivos(owner, repo)
        print(f"  📁 Arquivos relevantes encontrados: {len(arquivos)}")
        
        # Identifica arquivos-chave
        arquivos_chave = [a for a in arquivos if any(k in a["path"].lower() for k in ["setup.py", "requirements.txt", "package.json", "dockerfile", "config", "main.py", "app.py", "index.js"])]
        if arquivos_chave:
            print(f"  🔑 Arquivos-chave identificados: {', '.join(a['path'] for a in arquivos_chave[:5])}")
        print()
        
        # 4. Análise de Sincronicidade
        sincronicidade = self.analisar_sincronicidade(metadados, readme, arquivos)
        
        print("  📊 ANÁLISE DE SINCRONICIDADE COM SOUSA 2.0:")
        print(f"     🧬 Índice de Sincronicidade: {sincronicidade['indice']}%")
        print(f"     ⚖️  Veredito: {sincronicidade['veredito']}")
        print(f"     💻 Linguagem compatível: {'✅ Sim' if sincronicidade['linguagem_compativel'] else '⚠️  Verificar'}")
        print(f"     📜 Licença compatível: {'✅ Sim' if sincronicidade['licenca_compativel'] else '⚠️  Verificar'}")
        print()
        print("     Critérios detalhados:")
        for criterio, score in sincronicidade['criterios'].items():
            barra = "█" * score + "░" * (5 - min(score, 5))
            print(f"       {criterio:20s} {barra} ({score})")
        print()
        
        # 5. Gera relatório em arquivo
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = self.reports_dir / f"repo_{owner}_{repo}_{timestamp}.md"
        
        relatorio = f"""# Relatório de Análise de Repositório - SOUSA 2.0

**Data:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**URL:** {url}
**Repositório:** {metadados['nome_completo']}

## Metadados
- **Descrição:** {metadados['descricao']}
- **Estrelas:** {metadados['estrelas']} | **Forks:** {metadados['forks']}
- **Linguagem:** {metadados['linguagem_principal']}
- **Licença:** {metadados['licenca']}
- **Tópicos:** {', '.join(metadados['topicos']) if metadados['topicos'] else 'Nenhum'}

## Sincronicidade com SOUSA 2.0
- **Índice:** {sincronicidade['indice']}%
- **Veredito:** {sincronicidade['veredito']}
- **Linguagem Compatível:** {sincronicidade['linguagem_compativel']}
- **Licença Compatível:** {sincronicidade['licenca_compativel']}

## Estrutura de Arquivos ({len(arquivos)} relevantes)
"""
        for a in arquivos[:30]:
            relatorio += f"- `{a['path']}` ({a['size']} bytes)\n"
        
        relatorio += f"""
## README (Excerto)
{readme[:1500]}

## Recomendações de Adaptação
1. **Extração de Módulos:** Identificar funções/classes reutilizáveis para integração ao ecossistema.
2. **Adaptação de Linguagem:** {"Compatível nativamente" if sincronicidade['linguagem_compativel'] else "Requer tradução ou wrapper"}.
3. **Integração com Antigravity:** Submeter ao Orquestrador Antigravity para planejamento de absorção.
4. **Registro no DNA:** Se aprovado, registrar como capacidade externa assimilada.
"""
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(relatorio)
        
        print("="*80)
        print(f"  🟢 RELATÓRIO SALVO: {report_file}")
        print("="*80)
        
        return report_file

    def modo_interativo(self):
        """Loop interativo para análise de múltiplos repositórios."""
        print("\n" + "="*80)
        print("  🦁 SOUSA 2.0: MODO DE ANÁLISE DE REPOSITÓRIOS")
        print("  Digite a URL de um repositório GitHub para analisar.")
        print("  Digite 'sair' para encerrar.")
        print("="*80)
        
        while True:
            url = input("\n🔗 URL do repositório (ou 'sair'): ").strip()
            if url.lower() in ['sair', 'exit', 'q', '0']:
                print("🦁 Análise encerrada. SOUSA 2.0 em espera.")
                break
            if not url:
                continue
            if 'github.com' not in url:
                url = f"https://github.com/{url}"
            
            self.gerar_relatorio(url)


if __name__ == "__main__":
    import sys
    analyzer = SousaRepoAnalyzer()
    
    if len(sys.argv) > 1:
        # Modo direto: python sousa_repo_analyzer.py https://github.com/owner/repo
        analyzer.gerar_relatorio(sys.argv[1])
    else:
        # Modo interativo
        analyzer.modo_interativo()
