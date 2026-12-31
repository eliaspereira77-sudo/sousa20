
import os, sys, platform, shutil
from pathlib import Path
from enum import Enum
class Ambiente(Enum):
    WINDOWS_DESKTOP = "windows_desktop"
    ANDROID_TERMUX = "android_termux"
    USB_PORTATIL = "usb_portatil"
    CLOUD_WEB = "cloud_web"
    DESCONHECIDO = "desconhecido"
class EnvironmentDetector:
    def __init__(self):
        self.ambiente = self._detectar_ambiente()
        self.capacidades = self._mapear_capacidades()
    def _detectar_ambiente(self):
        if "ANDROID_ROOT" in os.environ or "TERMUX_VERSION" in os.environ: return Ambiente.ANDROID_TERMUX
        if platform.system() == "Windows":
            try:
                path_atual = Path.cwd().resolve()
                drive_atual = path_atual.drive
                drive_sistema = os.environ.get("SystemDrive", "C:")
                if drive_atual != drive_sistema and drive_atual in ["D:", "E:", "F:", "G:", "H:"]: return Ambiente.USB_PORTATIL
            except: pass
            return Ambiente.WINDOWS_DESKTOP
        return Ambiente.DESCONHECIDO
    def _mapear_capacidades(self):
        caps = {"ambiente": self.ambiente.value, "python_version": sys.version.split()[0], "platform": platform.platform(), "path_raiz": str(Path.cwd())}
        if self.ambiente == Ambiente.WINDOWS_DESKTOP:
            caps.update({"rclone_disponivel": shutil.which("rclone") is not None, "ffmpeg_disponivel": shutil.which("ffmpeg") is not None, "git_disponivel": shutil.which("git") is not None, "powershell_scripts": True, "build_instalavel": True, "sync_nuvem": True})
        return caps
    def get_ambiente(self): return self.ambiente.value
    def get_capacidades(self): return self.capacidades
    def eh_capaz(self, capacidade): return self.capacidades.get(capacidade, False)
DETECTOR = EnvironmentDetector()
