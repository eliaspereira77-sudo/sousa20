#!/usr/bin/env python3
"""
SOUSA 2.0 - Motor Unificado: Agente Sincronizador + Agente Otimizador (SSOT)
Fundador: Elias Pereira de Sousa | Governanca: SOUSA_GUARDIAN (0,01%) | Regra 0800
"""
import hashlib, os, platform, re, shutil, subprocess, sys
from pathlib import Path

IS_WIN = platform.system() == "Windows"
ROOT = Path.cwd() if (Path.cwd() / "core").exists() else (
    Path.home() / "OneDrive" / "Área de Trabalho" / "SOUSA_2.0_PRODUCAO" if IS_WIN else Path.home() / "sousa_2_0"
)
CORE = ROOT / "core"
PII_RE = re.compile(r"(\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|sk-[a-zA-Z0-9]{20,}|AIza[0-9A-Za-z\-_]{35}|ghp_[a-zA-Z0-9]{36})")

def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, check=False)

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def audit_guardian():
    for f in CORE.glob("*"):
        if f.is_file() and f.suffix in (".json", ".py", ".md", ".txt"):
            txt = f.read_text(encoding="utf-8", errors="ignore")
            if PII_RE.search(txt):
                raise RuntimeError(f"[BLOQUEIO SOUSA_GUARDIAN] Dado sensivel detectado em {f.name}")
            if f.suffix == ".py" and len(txt.splitlines()) > 350:
                raise RuntimeError(f"[BLOQUEIO SSOT] {f.name} excede 350 linhas.")
    print("[SOUSA_GUARDIAN] Trava Anti-PII e teto MAX_LINES<=350 aprovados.")

def otimizar():
    for z in ROOT.glob("*.zip"):
        z.unlink(missing_ok=True)
    if shutil.which("rclone"):
        run(["rclone", "dedupe", "SOUSA_DRIVE:SOUSA_2.0_PRODUCAO/core", "--dedupe-mode", "newest"])
        run(["rclone", "dedupe", "SOUSA_DRIVE:SOUSA_2.0_POOL/core", "--dedupe-mode", "newest"])
    if (ROOT / ".git").exists():
        bundle = CORE / "sousa20.bundle"
        run(["git", "bundle", "create", str(bundle), "--all"], cwd=ROOT)
        if bundle.exists():
            digest = sha256_file(bundle)
            (CORE / "sousa20.bundle.sha256").write_text(f"{digest}  sousa20.bundle\n", encoding="utf-8")
    print("[OTIMIZADOR] Faxina local, deduplicacao Drive e bundle binario selado concluidos.")

def sincronizar():
    audit_guardian()
    if (ROOT / ".git").exists():
        run(["git", "pull", "--rebase"], cwd=ROOT)
    otimizar()
    json_ssot = CORE / "SOUSA_CARDAN_SSOT.json"
    if json_ssot.exists():
        h_json = sha256_file(json_ssot)
        (CORE / "SOUSA_CARDAN_SSOT.sha256").write_text(f"{h_json}  SOUSA_CARDAN_SSOT.json\n", encoding="utf-8")
        print(f"[RECIBO SSOT] SOUSA_CARDAN_SSOT.json -> SHA-256: {h_json}")
    if IS_WIN and Path("C:/SOUSA_2.0_ESPELHO").exists():
        run(["robocopy", str(CORE), "C:\\SOUSA_2.0_ESPELHO\\core", "/MIR", "/NFL", "/NDL", "/NJH", "/NJS"])
        print("[ESPELHO] C:\\SOUSA_2.0_ESPELHO\\core atualizado.")
    if shutil.which("rclone"):
        run(["rclone", "copy", str(CORE), "SOUSA_DRIVE:SOUSA_2.0_POOL/core", "--checksum"])
        run(["rclone", "copy", str(CORE), "SOUSA_DRIVE:SOUSA_2.0_PRODUCAO/core", "--checksum"])
        print("[DRIVE] Sincronia binaria com checksum concluida.")
    if (ROOT / ".git").exists():
        run(["git", "add", "core/SOUSA_CARDAN_SSOT.json", "core/SOUSA_CARDAN_SSOT.sha256", "core/sousa_sync_master.py"], cwd=ROOT)
        run(["git", "commit", "-m", "chore(sync): ciclo unificado sincronizador + otimizador"], cwd=ROOT)
        run(["git", "push"], cwd=ROOT)
        print("[GITHUB] Repositorio canonico atualizado.")
    print("[CONCLUIDO] Operacao sob demanda finalizada. Consumo residual: 0%.")

if __name__ == "__main__":
    sincronizar()