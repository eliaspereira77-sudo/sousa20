#!/usr/bin/env python3
"""
SOUSA gStack REA Engine v1.0 - Clean-Room (Regra 0800 | SOUSA_GUARDIAN)
Integra os 3 deltas puros: Diff-Doc Sync, Trava /freeze + never-print-secrets e /autoplan com Snapshot SHA-256.
"""
import argparse, hashlib, json, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

FREEZE_FILE = Path(".sousa_freeze.json")
DOC_TARGETS = ("README.md", "AGENTS.md", "ARCHITECTURE.md", "TODOS.md")
SECRET_PATTERNS = [
    r"(?i)(api[_-]?key|token|secret|password|passwd|auth)\s*[:=]\s*['\"]?([A-Za-z0-9_\-\.]{12,})['\"]?",
    r"\b(ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{30,}|sk-[A-Za-z0-9]{20,})\b",
]


def mask_secrets(text: str) -> str:
    """Regra global never-print-secrets: mascara chaves antes de qualquer log/stdout."""
    masked = text
    for pat in SECRET_PATTERNS:
        masked = re.sub(pat, "[SOUSA_GUARDIAN:SEGREDO_MASCARADO]", masked)
    return masked


def run_git(args: list[str]) -> str:
    res = subprocess.run(["git", *args], capture_output=True, text=True, check=False)
    return mask_secrets((res.stdout or res.stderr).strip())


def cmd_freeze(folder: str | None, unlock: bool) -> None:
    if unlock:
        if FREEZE_FILE.exists():
            FREEZE_FILE.unlink()
        print("[FREEZE] Trava removida. Escopo liberado para a whitelist do repositorio.")
        return
    if not folder:
        state = json.loads(FREEZE_FILE.read_text()) if FREEZE_FILE.exists() else None
        print(f"[FREEZE] Estado atual: {state or 'DESATIVADO'}")
        return
    target = str(Path(folder).resolve())
    FREEZE_FILE.write_text(json.dumps({"frozen_dir": target, "ts": datetime.now(timezone.utc).isoformat()}, indent=2))
    print(f"[FREEZE] Escrita trancada exclusivamente em: {target}")


def cmd_diff_doc_sync() -> None:
    changed = [f for f in run_git(["diff", "--name-only", "HEAD"]).splitlines() if f]
    if not changed:
        print("[DIFF-DOC SYNC] Nenhuma alteracao pendente no git diff.")
        return
    if FREEZE_FILE.exists():
        frozen = Path(json.loads(FREEZE_FILE.read_text())["frozen_dir"])
        violations = [f for f in changed if not Path(f).resolve().is_relative_to(frozen)]
        if violations:
            print(f"[BLOQUEIO /freeze] Arquivos fora da subpasta congelada: {violations}")
            sys.exit(2)
    docs_present = [d for d in DOC_TARGETS if Path(d).exists()]
    docs_touched = [d for d in docs_present if d in changed]
    docs_stale = [d for d in docs_present if d not in docs_touched]
    print(f"[DIFF-DOC SYNC] Arquivos alterados ({len(changed)}): {', '.join(changed[:8])}")
    if docs_stale:
        print(f"[ALERTA SSOT] Revisar/atualizar documentacao defasada antes do push: {', '.join(docs_stale)}")
    else:
        print("[DIFF-DOC SYNC] Documentacao sincronizada com o diff.")


def cmd_autoplan(objetivo: str) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    head = run_git(["rev-parse", "HEAD"])
    digest = hashlib.sha256(f"{head}:{objetivo}:{ts}".encode()).hexdigest()[:12]
    tag = f"sousa-snap-{ts}-{digest}"
    run_git(["tag", "-a", tag, "-m", f"Snapshot /autoplan: {objetivo}"])
    plano = {
        "snapshot_tag": tag,
        "sha256_ref": digest,
        "objetivo": mask_secrets(objetivo),
        "gates": [
            {"fase": "1_CEO_ROAST_ROOM", "foco": "Escopo enxuto, ROI e Regra 0800"},
            {"fase": "2_DESIGN_UIUX_PRO_MAX", "foco": "Anti-Slop, Azul/Dourado/Branco e acessibilidade"},
            {"fase": "3_ENGENHARIA_SOUSA_QODER", "foco": "MAX_LINES<=350, SSOT in-place e testes"},
            {"fase": "4_GUARDIAN_001", "foco": "Trava Anti-PII + never-print-secrets + Diff-Doc Sync"},
        ],
    }
    print(json.dumps(plano, indent=2, ensure_ascii=False))


def main() -> None:
    p = argparse.ArgumentParser(description="SOUSA gStack REA Engine")
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("freeze")
    f.add_argument("folder", nargs="?")
    f.add_argument("--unlock", action="store_true")
    sub.add_parser("diff-doc-sync")
    ap = sub.add_parser("autoplan")
    ap.add_argument("objetivo")
    args = p.parse_args()
    if args.cmd == "freeze":
        cmd_freeze(args.folder, args.unlock)
    elif args.cmd == "diff-doc-sync":
        cmd_diff_doc_sync()
    elif args.cmd == "autoplan":
        cmd_autoplan(args.objetivo)


if __name__ == "__main__":
    main()
