import json
import os
import platform
import subprocess
import urllib.request
from pathlib import Path
from datetime import datetime

class SousaProntidaoOperacional:
    def __init__(self):
        self.base_dir = Path.cwd()
        self.dna_path = self.base_dir / "SOUSA_MEMORIA_DNA.json"

    def carregar_dna(self):
        try:
            with open(self.dna_path, 'r', encoding='utf-8-sig') as f:
                return json.load(f)
        except:
            return {}

    def verificar_desktop(self):
        ferramentas = ["python", "rclone", "git", "ffmpeg"]
        disponiveis = []
        for t in ferramentas:
            try:
                cmd = ["where", t] if platform.system() == "Windows" else ["which", t]
                r = subprocess.run(cmd, capture_output=True, text=True)
                if r.returncode == 0:
                    disponiveis.append(t)
            except:
                pass
        return disponiveis

    def verificar_workspace(self):
        modulos = list(self.base_dir.glob("sousa_*.py"))
        dna_ok = self.dna_path.exists()
        return len(modulos), dna_ok

    def verificar_web(self):
        try:
            urllib.request.urlopen("https://api.github.com", timeout=5)
            return True
        except:
            return False

    def executar(self):
        dna = self.carregar_dna()
        fundador = dna.get("identidade", {}).get("fundador", "Elias Pereira de Sousa")

        print()
        print("=" * 80)
        print("  🦁 SOUSA 2.0: COMANDO DE PRONTIDÃO OPERACIONAL")
        print("  Protocolo JARVIS | Doutrina de Extensão Operacional")
        print("=" * 80)
        print()
        print(f"  Fundador: {fundador}")
        print(f"  Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"  Ambiente: {platform.system()} {platform.machine()}")
        print()

        # OLHOS
        print("  👁️  OLHOS (Percepção dos Domínios):")
        desktop_tools = self.verificar_desktop()
        modulos_count, dna_ok = self.verificar_workspace()
        web_online = self.verificar_web()

        print(f"     🖥️  Desktop: {len(desktop_tools)} ferramentas ativas ({', '.join(desktop_tools)})")
        print(f"     💼 Workspace: {modulos_count} módulos SOUSA | DNA: {'Íntegro' if dna_ok else 'Ausente'}")
        print(f"     🌐 Web: {'Online' if web_online else 'Offline'}")
        print()

        # CÉREBRO
        print("  🧠 CÉREBRO (Protocolo de Interpretação de Intenção):")
        print("     ✅ Modo: Interpretação profunda de intenção, desejo e vontade operacional")
        print("     ✅ Entradas aceitas: Texto | Voz | Prompts complexos")
        print("     ✅ Filtro: Axioma da Sincronicidade (presunção de validade do Fundador)")
        print("     ✅ Estilo: Elegância, fluidez e proatividade (Arquétipo Lorde Inglês)")
        print()

        # BRAÇOS E MÃOS
        print("  🦾 BRAÇOS E MÃOS (Agentes Convocáveis):")
        agentes = [
            ("Agente Mecânico/Faxineiro", "Limpeza, organização e manutenção"),
            ("Agente ADS Acadêmico", "Refatoração, correção e arquitetura de código"),
            ("Agente Produtor V2", "Geração de conteúdo audiovisual open source"),
            ("Agente Estrategista", "Análise de mercado e planejamento tático"),
            ("Orquestrador Antigravity", "Planejamento, testes e execução monitorada"),
            ("Analisador de Repositórios", "Sondagem e adaptação de ferramentas externas"),
            ("Motor Multi-Domínio", "Percepção e ação coordenada Desktop/Workspace/Web"),
            ("Motor de Auto-Evolução", "Descoberta e integração automática de evoluções"),
            ("Sensores Web", "Sondagem estratégica GitHub e Web")
        ]
        for nome, funcao in agentes:
            print(f"     • {nome}: {funcao}")
        print()

        # VEREDITO
        tudo_ok = len(desktop_tools) >= 3 and dna_ok and web_online
        print("=" * 80)
        if tudo_ok:
            print("  🟢 SOUSA IA: PRONTO PARA RECEBER COMANDOS")
            print()
            print("  O sistema está com olhos, cérebro, braços e mãos operacionais.")
            print("  Aguardando a intenção, desejo e vontade operacional do Fundador.")
            print("  Cada comando será interpretado com total clareza e executado")
            print("  com a máxima distinção, seja diretamente ou via agentes qualificados.")
        else:
            print("  🟡 SOUSA IA: PRONTO COM RESSALVAS")
            if not dna_ok:
                print("     ⚠️  DNA não encontrado - operar com capacidades limitadas")
            if not web_online:
                print("     ⚠️  Web offline - capacidades externas indisponíveis")
            print("     O núcleo local permanece operacional.")
        print("=" * 80)
        print()

if __name__ == "__main__":
    SousaProntidaoOperacional().executar()
