import re
from pathlib import Path

PASTA = Path("sousa-connect")
ARQUIVOS = [Path("sousa-connect/index.html")]

REGRAS = [
    ("P0-XSS", r"\.innerHTML\s*=", "Uso de innerHTML (risco de XSS). Troque por textContent ou escapeHTML()."),
    ("P0-EVAL", r"\b(eval|new Function)\s*\(", "Execução dinâmica de código proibida (risco crítico)."),
    ("P0-PII-EMAIL", r"[a-zA-Z0-9._%+-]+@gmail\.com", "E-mail pessoal exposto no código público."),
    ("P0-PII-TEL", r"\(94\)\s*9\d{4}-?\d{4}", "Número de WhatsApp/telefone exposto no código público."),
    ("P0-MOJIBAKE", r"ðŸ|Ã£|Ã§|Ã©|Ã¡|Ã³", "Corrupção de encoding UTF-8 (Mojibake) detectada."),
    ("P1-LINK-JS", r"href\s*=\s*['\"]javascript:", "Link com protocolo javascript: (vetor de XSS)."),
    ("P1-TARGET-BLANK", r"target=['\"]_blank['\"](?!.*noopener)", "target=_blank sem rel='noopener noreferrer' (risco de tabnabbing)."),
]

if not ARQUIVOS:
    print(f"[AVISO] Nenhum arquivo .html ou .js encontrado em: {PASTA.resolve()}")
    raise SystemExit(1)

total_falhas = 0
for arq in ARQUIVOS:
    texto = arq.read_text(encoding="utf-8", errors="replace")
    linhas = texto.splitlines()
    print(f"\n=== AUDITORIA FORENSE: {arq} ({len(linhas)} linhas) ===")

    # Checagens globais de HTML
    if arq.suffix == ".html":
        if 'charset="UTF-8"' not in texto and "charset='UTF-8'" not in texto and "charset=utf-8" not in texto.lower():
            print("  [P0-ENCODING] Falta <meta charset='UTF-8'> no <head>.")
            total_falhas += 1
        if "Content-Security-Policy" not in texto:
            print("  [P1-CSP] Falta meta tag Content-Security-Policy (CSP) para blindagem contra XSS.")
            total_falhas += 1

    for num, linha in enumerate(linhas, 1):
        for codigo, padrao, desc in REGRAS:
            if re.search(padrao, linha):
                print(f"  [{codigo}] Linha {num}: {desc}")
                total_falhas += 1

print(f"\n=== VEREDITO FINAL: {total_falhas} ponto(s) de correção encontrado(s) ===")


