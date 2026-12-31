import os
import sys
import json
import subprocess
import urllib.request
import urllib.error
from pathlib import Path
from datetime import datetime
import platform

class SousaMultiDomainOperator:
    def __init__(self):
        self.base_dir = Path.cwd()
        self.dna_path = self.base_dir / "SOUSA_MEMORIA_DNA.json"
        self.status_dir = self.base_dir / "artifacts" / "domain_status"
        self.status_dir.mkdir(parents=True, exist_ok=True)
        
        # Define os três domínios operacionais
        self.domains = {
            "desktop": {
                "nome": "Desktop (Windows/Linux)",
                "capacidades": [
                    "executar_comandos_sistema",
                    "gerenciar_arquivos",
                    "monitorar_processos",
                    "executar_scripts_python_powershell",
                    "gerenciar_servicos_locais"
                ],
                "acoes_disponiveis": []
            },
            "workspace": {
                "nome": "Workspace (Ambiente de Trabalho)",
                "capacidades": [
                    "gerenciar_projetos",
                    "orquestrar_modulos_sousa",
                    "sincronizar_com_nuvem",
                    "gerar_relatorios",
                    "executar_pipelines"
                ],
                "acoes_disponiveis": []
            },
            "web": {
                "nome": "Web (Internet e APIs)",
                "capacidades": [
                    "consultar_apis_publicas",
                    "analisar_repositorios_github",
                    "monitorar_servicos_online",
                    "sincronizar_com_google_drive",
                    "executar_web_sensors"
                ],
                "acoes_disponiveis": []
            }
        }

    def _log(self, message, level="INFO"):
        """Log com padrão visual SOUSA 2.0."""
        prefix = "🟢" if level == "SUCCESS" else "🔵" if level == "INFO" else "🔴"
        print(f"{prefix} [{level}] {message}")

    def perceber_desktop(self):
        """Percebe o estado atual do Desktop."""
        self._log("Percebendo estado do Desktop...", "INFO")
        
        status = {
            "timestamp": datetime.now().isoformat(),
            "sistema_operacional": platform.system(),
            "versao_os": platform.version(),
            "arquitetura": platform.machine(),
            "usuario": os.getenv("USERNAME") or os.getenv("USER"),
            "diretorio_atual": str(self.base_dir),
            "espaco_disco_gb": self._get_disk_space(),
            "processos_criticos": self._check_critical_processes(),
            "python_version": platform.python_version(),
            "ferramentas_disponiveis": self._check_tools()
        }
        
        return status

    def perceber_workspace(self):
        """Percebe o estado atual do Workspace."""
        self._log("Percebendo estado do Workspace...", "INFO")
        
        # Lista módulos SOUSA presentes
        modulos_sousa = []
        for pattern in ["sousa_*.py", "*.ps1", "*.sh"]:
            for f in self.base_dir.glob(pattern):
                modulos_sousa.append(f.name)
        
        # Verifica integridade do DNA
        dna_integrity = "OK" if self.dna_path.exists() else "MISSING"
        
        status = {
            "timestamp": datetime.now().isoformat(),
            "diretorio_raiz": str(self.base_dir),
            "modulos_sousa_presentes": modulos_sousa,
            "total_modulos": len(modulos_sousa),
            "dna_integrity": dna_integrity,
            "artifacts_presentes": self._list_artifacts(),
            "sincronizacao_nuvem": self._check_rclone_status()
        }
        
        return status

    def perceber_web(self):
        """Percebe o estado atual da Web."""
        self._log("Percebendo estado da Web...", "INFO")
        
        # Testa conectividade
        connectivity = self._test_internet()
        
        # Verifica status de serviços críticos
        servicos = {
            "google_drive": self._check_google_drive(),
            "github_api": self._check_github_api(),
            "pollinations_ai": self._check_pollinations()
        }
        
        status = {
            "timestamp": datetime.now().isoformat(),
            "conectividade_internet": connectivity,
            "servicos_online": servicos,
            "servicos_disponiveis": sum(1 for s in servicos.values() if s["status"] == "OK"),
            "total_servicos": len(servicos)
        }
        
        return status

    def _get_disk_space(self):
        """Retorna espaço livre em disco."""
        try:
            if platform.system() == "Windows":
                import ctypes
                free_bytes = ctypes.c_ulonglong(0)
                ctypes.windll.kernel32.GetDiskFreeSpaceExW(
                    ctypes.c_wchar_p("C:\\"),
                    None,
                    None,
                    ctypes.pointer(free_bytes)
                )
                return round(free_bytes.value / (1024**3), 2)
            else:
                st = os.statvfs("/")
                return round((st.f_bavail * st.f_frsize) / (1024**3), 2)
        except:
            return "Desconhecido"

    def _check_critical_processes(self):
        """Verifica processos críticos do SOUSA 2.0."""
        return {
            "python": True,
            "rclone": self._is_tool_available("rclone"),
            "git": self._is_tool_available("git")
        }

    def _check_tools(self):
        """Verifica ferramentas disponíveis no sistema."""
        tools = ["python", "rclone", "git", "ffmpeg", "yt-dlp"]
        available = []
        for tool in tools:
            if self._is_tool_available(tool):
                available.append(tool)
        return available

    def _is_tool_available(self, tool_name):
        """Verifica se uma ferramenta está disponível no PATH."""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(["where", tool_name], capture_output=True, text=True)
            else:
                result = subprocess.run(["which", tool_name], capture_output=True, text=True)
            return result.returncode == 0
        except:
            return False

    def _list_artifacts(self):
        """Lista artefatos gerados pelo SOUSA 2.0."""
        artifacts = []
        artifacts_dir = self.base_dir / "artifacts"
        if artifacts_dir.exists():
            for subdir in artifacts_dir.iterdir():
                if subdir.is_dir():
                    count = len(list(subdir.glob("*")))
                    artifacts.append({"nome": subdir.name, "itens": count})
        return artifacts

    def _check_rclone_status(self):
        """Verifica status do Rclone."""
        try:
            result = subprocess.run(
                ["rclone", "listremotes"],
                capture_output=True,
                text=True,
                timeout=5
            )
            remotes = result.stdout.strip().split("\n")
            return {
                "status": "OK" if "SOUSA_DRIVE:" in remotes else "NOT_CONFIGURED",
                "remotes_configurados": [r for r in remotes if r]
            }
        except:
            return {"status": "ERROR", "remotes_configurados": []}

    def _test_internet(self):
        """Testa conectividade com a internet."""
        try:
            urllib.request.urlopen("https://www.google.com", timeout=5)
            return "ONLINE"
        except:
            return "OFFLINE"

    def _check_google_drive(self):
        """Verifica acesso ao Google Drive via Rclone."""
        try:
            result = subprocess.run(
                ["rclone", "lsd", "SOUSA_DRIVE:", "--max-depth", "1"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return {"status": "OK" if result.returncode == 0 else "ERROR"}
        except:
            return {"status": "UNAVAILABLE"}

    def _check_github_api(self):
        """Verifica acesso à API do GitHub."""
        try:
            urllib.request.urlopen("https://api.github.com", timeout=5)
            return {"status": "OK"}
        except:
            return {"status": "UNAVAILABLE"}

    def _check_pollinations(self):
        """Verifica acesso ao Pollinations.ai."""
        try:
            urllib.request.urlopen("https://image.pollinations.ai", timeout=5)
            return {"status": "OK"}
        except:
            return {"status": "UNAVAILABLE"}

    def gerar_painel_operacional(self):
        """Gera painel completo de estado operacional dos três domínios."""
        print("\n" + "="*80)
        print("  🦁 SOUSA 2.0: PAINEL DE CONSCIÊNCIA OPERACIONAL MULTI-DOMÍNIO")
        print("="*80)
        
        # Percebe os três domínios
        desktop_status = self.perceber_desktop()
        workspace_status = self.perceber_workspace()
        web_status = self.perceber_web()
        
        # Exibe painel
        print("\n🖥️  DOMÍNIO 1: DESKTOP")
        print(f"   Sistema: {desktop_status['sistema_operacional']} {desktop_status['versao_os']}")
        print(f"   Arquitetura: {desktop_status['arquitetura']}")
        print(f"   Usuário: {desktop_status['usuario']}")
        print(f"   Espaço em disco: {desktop_status['espaco_disco_gb']} GB livre")
        print(f"   Python: {desktop_status['python_version']}")
        print(f"   Ferramentas disponíveis: {', '.join(desktop_status['ferramentas_disponiveis'])}")
        
        print("\n💼 DOMÍNIO 2: WORKSPACE")
        print(f"   Diretório raiz: {workspace_status['diretorio_raiz']}")
        print(f"   Módulos SOUSA presentes: {workspace_status['total_modulos']}")
        print(f"   Integridade do DNA: {workspace_status['dna_integrity']}")
        print(f"   Sincronização com nuvem: {workspace_status['sincronizacao_nuvem']['status']}")
        
        print("\n🌐 DOMÍNIO 3: WEB")
        print(f"   Conectividade: {web_status['conectividade_internet']}")
        print(f"   Serviços online: {web_status['servicos_disponiveis']}/{web_status['total_servicos']}")
        for servico, status in web_status['servicos_online'].items():
            icon = "✅" if status['status'] == "OK" else "❌"
            print(f"     {icon} {servico}: {status['status']}")
        
        # Salva painel em arquivo
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        panel_file = self.status_dir / f"painel_operacional_{timestamp}.json"
        
        painel_completo = {
            "timestamp": datetime.now().isoformat(),
            "desktop": desktop_status,
            "workspace": workspace_status,
            "web": web_status
        }
        
        with open(panel_file, 'w', encoding='utf-8') as f:
            json.dump(painel_completo, f, ensure_ascii=False, indent=2)
        
        print(f"\n{'='*80}")
        print(f"  🟢 PAINEL SALVO: {panel_file}")
        print(f"{'='*80}\n")
        
        return painel_completo

    def sugerir_acoes(self, painel):
        """Sugere ações operacionais com base no estado atual."""
        print("\n🎯 AÇÕES SUGERIDAS COM BASE NO ESTADO ATUAL:")
        
        acoes = []
        
        # Sugestões baseadas no Desktop
        if isinstance(painel['desktop']['espaco_disco_gb'], (int, float)) and painel['desktop']['espaco_disco_gb'] < 10:
            acoes.append({
                "dominio": "desktop",
                "acao": "liberar_espaco_em_disco",
                "prioridade": "ALTA",
                "descricao": "Espaço em disco crítico. Executar Agente Mecânico/Faxineiro."
            })
        
        if not painel['desktop']['processos_criticos']['rclone']:
            acoes.append({
                "dominio": "desktop",
                "acao": "verificar_instalacao_rclone",
                "prioridade": "MEDIA",
                "descricao": "Rclone não detectado. Verificar instalação."
            })
        
        # Sugestões baseadas no Workspace
        if painel['workspace']['dna_integrity'] == "MISSING":
            acoes.append({
                "dominio": "workspace",
                "acao": "restaurar_dna_da_nuvem",
                "prioridade": "CRITICA",
                "descricao": "DNA não encontrado. Restaurar de SOUSA_DRIVE:SOUSA ITINGA V2/"
            })
        
        if painel['workspace']['sincronizacao_nuvem']['status'] != "OK":
            acoes.append({
                "dominio": "workspace",
                "acao": "sincronizar_com_nuvem",
                "prioridade": "ALTA",
                "descricao": "Sincronização com nuvem não configurada ou com erro."
            })
        
        # Sugestões baseadas na Web
        if painel['web']['conectividade_internet'] == "OFFLINE":
            acoes.append({
                "dominio": "web",
                "acao": "operar_em_modo_offline",
                "prioridade": "INFO",
                "descricao": "Sem internet. Operar apenas com capacidades locais."
            })
        
        if painel['web']['servicos_online']['google_drive']['status'] != "OK":
            acoes.append({
                "dominio": "web",
                "acao": "reconfigurar_rclone_google_drive",
                "prioridade": "ALTA",
                "descricao": "Google Drive inacessível. Reconfigurar Rclone."
            })
        
        # Exibe ações
        if not acoes:
            print("   ✅ Nenhuma ação crítica necessária. Sistema operacional em estado ótimo.")
        else:
            for i, acao in enumerate(acoes, 1):
                prioridade_color = "🔴" if acao['prioridade'] == "CRITICA" else "🟡" if acao['prioridade'] == "ALTA" else "🔵"
                print(f"   {i}. {prioridade_color} [{acao['prioridade']}] {acao['acao']}")
                print(f"      → {acao['descricao']}")
        
        return acoes


if __name__ == "__main__":
    operator = SousaMultiDomainOperator()
    painel = operator.gerar_painel_operacional()
    acoes = operator.sugerir_acoes(painel)
