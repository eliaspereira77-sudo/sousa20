
import sys, shutil, json
from pathlib import Path
from datetime import datetime
sys.path.insert(0, str(Path(__file__).parent.parent))
import sys
import io
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from utils.logger import setup_logger
from core.database import SousaDB
from utils.environment_detector import DETECTOR
from utils.schedule_awareness import SCHEDULE
logger = setup_logger("HealthAgent")
class HealthAgent:
    def __init__(self):
        self.db = SousaDB()
        self.base_dir = Path.cwd()
        self.ambiente = DETECTOR.get_ambiente()
        self.modo = SCHEDULE.modo_operacional()
        logger.info(f"HealthAgent inicializado em {self.ambiente} (Modo: {self.modo})")
    def verificar_disco(self):
        total, used, free = shutil.disk_usage(str(self.base_dir))
        percent_free = round((free / total) * 100, 1)
        result = {"timestamp": datetime.now().isoformat(), "total_gb": round(total / (1024**3), 2), "free_gb": round(free / (1024**3), 2), "percent_free": percent_free, "status": "OK" if percent_free > 20 else "ATENCAO" if percent_free > 10 else "CRITICO"}
        self.db.set_state("ultimo_check_disco", f"{percent_free}% livre")
        self.db.log_execution("HealthAgent", "verificar_disco", "SUCCESS", f"{percent_free}% livre")
        return result
    def verificar_modulos_criticos(self):
        criticos = ["SOUSA_MEMORIA_DNA.json", "SOUSA_MASTER_INDEX.md", "SOUSA_COFRE_CHAVES.json", "core/database.py", "utils/logger.py", "requirements.txt"]
        status = {m: "OK" if (self.base_dir / m).exists() else "AUSENTE" for m in criticos}
        ausentes = [k for k, v in status.items() if v == "AUSENTE"]
        result = {"timestamp": datetime.now().isoformat(), "total_modulos": len(criticos), "modulos_ok": len(criticos) - len(ausentes), "ausentes": ausentes, "status": "OK" if not ausentes else "INCOMPLETO"}
        self.db.log_execution("HealthAgent", "verificar_modulos", result["status"], f"{result['modulos_ok']}/{result['total_modulos']} OK")
        return result
    def verificar_integridade_jsons(self):
        criticos = ["SOUSA_MEMORIA_DNA.json", "SOUSA_COFRE_CHAVES.json"]
        status = {}
        for arquivo in criticos:
            path = self.base_dir / arquivo
            if not path.exists(): status[arquivo] = "AUSENTE"; continue
            try:
                with open(path, 'r', encoding='utf-8') as f: json.load(f)
                status[arquivo] = "VÁLIDO"
            except json.JSONDecodeError: status[arquivo] = "CORROMPIDO"
        return status
    def relatorio_completo(self):
        logger.info("Gerando relatório completo")
        disco = self.verificar_disco()
        modulos = self.verificar_modulos_criticos()
        jsons = self.verificar_integridade_jsons()
        json_ok = all(v == "VÁLIDO" for v in jsons.values())
        saude = "SAUDAVEL" if (disco["status"] == "OK" and modulos["status"] == "OK" and json_ok) else "ATENCAO"
        if not json_ok: saude = "CRITICO"
        return {"timestamp": datetime.now().isoformat(), "ambiente": self.ambiente, "modo": self.modo, "disco": disco, "modulos": modulos, "integridade_jsons": jsons, "saude_geral": saude}
    def close(self): self.db.close()
if __name__ == "__main__":
    agent = HealthAgent()
    try:
        relatorio = agent.relatorio_completo()
        print("\n" + "="*70)
        print("  🦁 RELATÓRIO DE SAÚDE DO ECOSISTEMA SOUSA 2.0")
        print("="*70)
        print(f"  Ambiente: {relatorio['ambiente']} | Modo: {relatorio['modo']}")
        print(f"  Status Geral: {relatorio['saude_geral']}")
        print(f"  Disco: {relatorio['disco']['percent_free']}% livre ({relatorio['disco']['status']})")
        print(f"  Módulos: {relatorio['modulos']['modulos_ok']}/{relatorio['modulos']['total_modulos']} OK")
        if relatorio['modulos']['ausentes']: print(f"  Ausentes: {', '.join(relatorio['modulos']['ausentes'])}")
        print("  JSONs:")
        for nome, status in relatorio['integridade_jsons'].items(): print(f"     • {nome}: {status}")
        print("="*70)
    finally: agent.close()

