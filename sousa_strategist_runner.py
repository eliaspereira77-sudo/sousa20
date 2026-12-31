import os
import re
import json
from pathlib import Path
from datetime import datetime

class SousaStrategistRunner:
    def __init__(self):
        self.base_dir = Path.cwd()
        self.prompts_dir = self.base_dir / "SOUSA_PROMPTS_ESTRATEGIA"
        self.dna_path = self.base_dir / "SOUSA_MEMORIA_DNA.json"
        self.dna = self._load_dna()
        
    def _load_dna(self):
        try:
            with open(self.dna_path, 'r', encoding='utf-8-sig') as f:
                return json.load(f)
        except Exception:
            return {}

    def listar_prompts(self):
        if not self.prompts_dir.exists():
            print("❌ Diretório de prompts não encontrado. Execute a geração da biblioteca primeiro.")
            return []
        
        prompts = sorted([f for f in self.prompts_dir.glob("*.md") if f.is_file()])
        print("\n" + "="*80)
        print("  🦁 SOUSA 2.0: BIBLIOTECA ESTRATÉGICA DISPONÍVEL")
        print("="*80)
        for i, p in enumerate(prompts, 1):
            # Extrai o número e o nome do arquivo para exibir de forma limpa
            nome_limpo = p.stem.replace("_", " ").title()
            print(f"  [{i:02d}] {nome_limpo}")
        print("="*80)
        return prompts

    def extrair_variaveis(self, texto):
        # Encontra tudo que está entre colchetes, ex: [nicho/categoria]
        # Ignora colchetes que fazem parte de markdown como [texto](link)
        return re.findall(r'\[([^\]]+)\](?!\()', texto)

    def tentar_preencher_do_dna(self, variavel):
        """Tenta encontrar um valor relevante no DNA baseado no nome da variável."""
        v_lower = variavel.lower()
        
        # Mapeamento inteligente de palavras-chave para campos do DNA
        if "fundador" in v_lower or "comandante" in v_lower:
            return self.dna.get("identidade", {}).get("fundador", "Fundador")
        if "nicho" in v_lower or "categoria" in v_lower or "segmento" in v_lower:
            # Tenta achar no histórico ou capacidades
            return "Automação, Soberania Digital e Infoprodutos" # Valor padrão estratégico
        if "ecossistema" in v_lower or "sistema" in v_lower:
            return "SOUSA 2.0 (Ecossistema de Automação Soberana e Open Source)"
        if "valor" in v_lower or "reais" in v_lower or "r$" in v_lower:
            return "[Definir conforme capital disponível]"
            
        return None # Não encontrou, perguntar ao usuário

    def gerar_prompt(self, prompt_path):
        print(f"\n🔍 Lendo: {prompt_path.name}")
        with open(prompt_path, 'r', encoding='utf-8-sig') as f:
            texto_original = f.read()
            
        variaveis = self.extrair_variaveis(texto_original)
        # Remove duplicatas mantendo a ordem
        variaveis_unicas = list(dict.fromkeys(variaveis))
        
        if not variaveis_unicas:
            print("✅ Nenhuma variável encontrada. Prompt pronto para uso.")
            return texto_original

        print("\n🧠 Preenchendo contexto estratégico (Axioma da Sincronicidade ativo)...")
        substituicoes = {}
        
        for var in variaveis_unicas:
            # 1. Tenta achar no DNA
            valor_auto = self.tentar_preencher_do_dna(var)
            
            if valor_auto:
                substituicoes[f"[{var}]"] = valor_auto
                print(f"  ✅ Auto-preenchido: [{var}] -> '{valor_auto}'")
            else:
                # 2. Pergunta ao usuário com um default inteligente
                print(f"\n  ⚙️  Variável não mapeada no DNA: '{var}'")
                valor_user = input(f"  → Insira o valor (ou deixe em branco para manter '[{var}]'): ").strip()
                if valor_user:
                    substituicoes[f"[{var}]"] = valor_user
                    print(f"  ✅ Registrado: '{valor_user}'")
                else:
                    print(f"  ℹ️  Mantido como '[{var}]' para preenchimento manual posterior.")

        # Aplica todas as substituições
        texto_final = texto_original
        for chave, valor in substituicoes.items():
            texto_final = texto_final.replace(chave, valor)
            
        return texto_final

    def executar(self):
        prompts = self.listar_prompts()
        if not prompts:
            return
            
        escolha = input("\n👉 Digite o NÚMERO do prompt que deseja orquestrar (ou '0' para sair): ").strip()
        
        if escolha == '0':
            print("🦁 Operação encerrada. SOUSA 2.0 em espera.")
            return
            
        try:
            idx = int(escolha) - 1
            if 0 <= idx < len(prompts):
                prompt_escolhido = prompts[idx]
                texto_final = self.gerar_prompt(prompt_escolhido)
                
                # Salva em um arquivo de saída para fácil cópia
                output_file = self.base_dir / "PROMPT_PRONTO_PARA_USO.txt"
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(texto_final)
                    
                print("\n" + "="*80)
                print("  🟢 PROMPT ORQUESTRADO COM SUCESSO!")
                print("="*80)
                print(f"  💾 Salvo em: {output_file}")
                print("  📋 O texto final também é exibido abaixo para conferência:\n")
                print("-" * 80)
                print(texto_final)
                print("-" * 80)
                print("\n  ✅ Copie o texto acima ou abra o arquivo 'PROMPT_PRONTO_PARA_USO.txt'")
                print("="*80)
            else:
                print("❌ Número inválido.")
        except ValueError:
            print("❌ Entrada inválida. Digite um número.")

if __name__ == "__main__":
    runner = SousaStrategistRunner()
    runner.executar()
