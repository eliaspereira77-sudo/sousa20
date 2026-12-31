import urllib.request
import urllib.error
import json
import re
from datetime import datetime

class SousaWebSensors:
    def __init__(self):
        self.headers = {'User-Agent': 'SOUSA-IA-2.0-Web-Sensor/1.0 (Autonomous Ecosystem)'}
        
    def pesquisar_github_opensource(self, query, limit=5):
        """Sonda o GitHub por ferramentas open-source para enriquecimento do ecossistema."""
        print(f"  🔍 Sondando GitHub (Open Source): '{query}'")
        url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(query)}&sort=stars&order=desc&per_page={limit}"
        try:
            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode())
                resultados = []
                for item in data.get('items', []):
                    resultados.append({
                        "nome": item['name'],
                        "autor": item['owner']['login'],
                        "estrelas": item['stargazers_count'],
                        "descricao": item['description'],
                        "url": item['html_url']
                    })
                return resultados
        except Exception as e:
            return [{"erro": str(e)}]

    def pesquisar_web_macro(self, query, limit=5):
        """Sonda a web ampla (via DuckDuckGo HTML) para consciência de mercado e tendências."""
        print(f"  🔍 Sondando Web Macro (DuckDuckGo): '{query}'")
        # DuckDuckGo HTML search (sem API key, zero burocracia)
        url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
        try:
            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req, timeout=10) as response:
                html = response.read().decode('utf-8')
                # Extração simples de snippets (títulos e links)
                titulos = re.findall(r'<a class="result__url".*?>(.*?)</a>', html)
                snippets = re.findall(r'<a class="result__snippet".*?>(.*?)</a>', html)
                
                resultados = []
                for i in range(min(limit, len(snippets))):
                    # Limpeza básica de tags HTML
                    clean_snippet = re.sub('<.*?>', '', snippets[i])
                    resultados.append({
                        "titulo": titulos[i] if i < len(titulos) else "Link",
                        "resumo": clean_snippet.strip()
                    })
                return resultados
        except Exception as e:
            return [{"erro": str(e)}]

    def gerar_relatorio_macro_3d(self, foco):
        """Gera uma visão 3D 360° sobre um tema específico."""
        print("\n" + "="*80)
        print(f"  🦁 SOUSA 2.0: RELATÓRIO DE VISÃO MACRO EXTERNA 3D 360°")
        print(f"  🎯 Foco da Sondagem: {foco}")
        print("="*80 + "\n")
        
        print("[DIMENSÃO 1: PROFUNDIDADE OPEN SOURCE]")
        gh_results = self.pesquisar_github_opensource(f"{foco} open source automation")
        if "erro" not in gh_results[0]:
            for i, res in enumerate(gh_results, 1):
                print(f"  {i}. {res['nome']} (⭐ {res['estrelas']}) - {res['descricao']}")
        else:
            print(f"  ⚠️  Falha na sonda GitHub: {gh_results[0]['erro']}")
            
        print("\n[DIMENSÃO 2: LARGURA DE CONTEXTO NA WEB]")
        web_results = self.pesquisar_web_macro(foco)
        if "erro" not in web_results[0]:
            for i, res in enumerate(web_results, 1):
                print(f"  {i}. {res['titulo']}\n     ↳ {res['resumo'][:150]}...")
        else:
            print(f"  ⚠️  Falha na sonda Web: {web_results[0]['erro']}")
            
        print("\n[DIMENSÃO 3: ALTURA ESTRATÉGICA (SINCRONICIDADE)]")
        print("  → Análise: Os dados coletados devem ser avaliados pelo Agente ADS")
        print("  → Ação Sugerida: Verificar compatibilidade com o SOUSA_MEMORIA_DNA.json")
        print("="*80 + "\n")
        
        return {"foco": foco, "github": gh_results, "web": web_results, "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    sensor = SousaWebSensors()
    # Exemplo de execução: Sondar o estado da arte em automação de vídeos open source
    sensor.gerar_relatorio_macro_3d("automacao video open source")
