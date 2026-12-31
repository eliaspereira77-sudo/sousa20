import html
import json
import logging
import os
import re
import sqlite3
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime
from logging.handlers import RotatingFileHandler
from pathlib import Path

DB_PATH = Path("sousa_fila_estado.db")
SAIDA_DIR = Path("saidas_loop")
BLOG_MD_DIR = SAIDA_DIR / "tecnologia_viva"
BLOG_HTML_DIR = SAIDA_DIR / "tecnologia_viva_html"
LOG_PATH = Path("sousa_loop.log")
MAX_TENTATIVAS = 3
LIMITE_CONTEXTO_CHARS = 4000

FREELLM_URL = os.getenv("FREELLMAPI_URL", "http://127.0.0.1:31415/v1/chat/completions")
FREELLM_KEY = os.getenv("FREELLMAPI_KEY") or os.getenv("OPENROUTER_API_KEY") or "sousa-local"
FREELLM_MODEL = os.getenv("FREELLMAPI_MODEL", "auto")

OLLAMA_BASE = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "")


def configurar_log() -> logging.Logger:
    logger = logging.getLogger("sousa_loop")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        formato = logging.Formatter(
            "%(asctime)s | %(levelname)-5s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        arquivo_handler = RotatingFileHandler(
            LOG_PATH, maxBytes=1_000_000, backupCount=3, encoding="utf-8"
        )
        arquivo_handler.setFormatter(formato)
        logger.addHandler(arquivo_handler)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formato)
        logger.addHandler(console_handler)
    return logger


log = configurar_log()


def iniciar_ambiente():
    SAIDA_DIR.mkdir(exist_ok=True)
    BLOG_MD_DIR.mkdir(parents=True, exist_ok=True)
    BLOG_HTML_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo TEXT NOT NULL,
                payload TEXT NOT NULL,
                status TEXT DEFAULT 'pendente',
                tentativas INTEGER DEFAULT 0,
                motor_usado TEXT DEFAULT '',
                ultimo_erro TEXT DEFAULT ''
            )
        """)


def gerar_slug(texto: str, limite: int = 45) -> str:
    norm = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", norm.lower()).strip("-")
    return slug[:limite] or "rascunho"


def remover_frontmatter(texto: str) -> str:
    return re.sub(r"^---\s*\n.*?\n---\s*\n+", "", texto, count=1, flags=re.DOTALL)


def formatar_inline(linha: str) -> str:
    linha = html.escape(linha)
    linha = re.sub(
        r"\[([^\]]+)\]\((https?://[^\)]+)\)",
        r'<a href="\2" target="_blank" rel="noopener noreferrer">\1</a>',
        linha,
    )
    linha = re.sub(r"`([^`]+)`", r"<code>\1</code>", linha)
    linha = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", linha)
    linha = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", linha)
    return linha


def markdown_para_html(md: str) -> str:
    md = remover_frontmatter(md)
    linhas = md.splitlines()
    saida = []
    em_lista_ul = False
    em_lista_ol = False
    em_codigo = False
    buffer_codigo = []

    def fechar_listas():
        nonlocal em_lista_ul, em_lista_ol
        if em_lista_ul:
            saida.append("</ul>")
            em_lista_ul = False
        if em_lista_ol:
            saida.append("</ol>")
            em_lista_ol = False

    for linha in linhas:
        stripped = linha.strip()

        if stripped.startswith("```"):
            fechar_listas()
            if not em_codigo:
                em_codigo = True
                buffer_codigo = []
            else:
                em_codigo = False
                bloco = html.escape("\n".join(buffer_codigo))
                saida.append(f"<pre><code>{bloco}</code></pre>")
            continue

        if em_codigo:
            buffer_codigo.append(linha)
            continue

        if not stripped:
            fechar_listas()
            continue

        if stripped.startswith("### "):
            fechar_listas()
            saida.append(f"<h3>{formatar_inline(stripped[4:])}</h3>")
        elif stripped.startswith("## "):
            fechar_listas()
            saida.append(f"<h2>{formatar_inline(stripped[3:])}</h2>")
        elif stripped.startswith("# "):
            fechar_listas()
            saida.append(f"<h2>{formatar_inline(stripped[2:])}</h2>")
        elif re.match(r"^[-*]\s+", stripped):
            if em_lista_ol:
                saida.append("</ol>")
                em_lista_ol = False
            if not em_lista_ul:
                saida.append("<ul>")
                em_lista_ul = True
            item = re.sub(r"^[-*]\s+", "", stripped)
            saida.append(f"  <li>{formatar_inline(item)}</li>")
        elif re.match(r"^\d+\.\s+", stripped):
            if em_lista_ul:
                saida.append("</ul>")
                em_lista_ul = False
            if not em_lista_ol:
                saida.append("<ol>")
                em_lista_ol = True
            item = re.sub(r"^\d+\.\s+", "", stripped)
            saida.append(f"  <li>{formatar_inline(item)}</li>")
        else:
            fechar_listas()
            saida.append(f"<p>{formatar_inline(stripped)}</p>")

    fechar_listas()
    return "\n".join(saida)


def enfileirar(tipo: str, prompt: str):
    iniciar_ambiente()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO tarefas (tipo, payload) VALUES (?, ?)",
            (tipo, json.dumps({"prompt": prompt}, ensure_ascii=False)),
        )
    log.info(f"[FILA] Tarefa '{tipo}' adicionada: {prompt[:60]}")


def enxugar_contexto(texto: str) -> str:
    return texto[:LIMITE_CONTEXTO_CHARS].strip()


def montar_mensagens(tipo: str, prompt: str) -> list[dict]:
    if tipo == "tecnologia_viva":
        sistema = (
            "Você é o redator técnico do blog Tecnologia Viva (eliaspereiradesousa77.blogspot.com), "
            "parte do ecossistema SOUSA 2.0. Escreva em português do Brasil claro, prático e direto. "
            "Proibido usar clichês de IA ('no mundo atual', 'em suma', 'mergulhe fundo', 'revolucionário')."
        )
        usuario = (
            f"Escreva um rascunho completo em Markdown para o blog Tecnologia Viva sobre a pauta:\n"
            f"\"{prompt}\"\n\n"
            "Siga exatamente esta estrutura:\n"
            "1. # Título chamativo e otimizado para Google (SEO)\n"
            "2. **Meta Descrição:** (máximo 155 caracteres)\n"
            "3. **Marcadores (Blogger):** 4 a 6 tags separadas por vírgula\n"
            "4. Introdução curta indo direto ao problema prático (sem enrolação)\n"
            "5. 3 seções com subtítulos ## explicando o passo a passo, vantagens reais ou comparações\n"
            "6. ## Conclusão prática com chamada natural para acompanhar o canal @EliasPereiradeSousa1977 no YouTube."
        )
        return [
            {"role": "system", "content": sistema},
            {"role": "user", "content": usuario},
        ]

    return [
        {"role": "system", "content": "Você é um agente do ecossistema SOUSA 2.0. Responda de forma direta, técnica e em português do Brasil."},
        {"role": "user", "content": prompt},
    ]


def chamar_freellmapi(mensagens: list[dict]) -> tuple[str, str]:
    body = json.dumps({
        "model": FREELLM_MODEL,
        "messages": mensagens,
        "temperature": 0.5,
    }).encode("utf-8")

    req = urllib.request.Request(
        FREELLM_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {FREELLM_KEY}",
            "User-Agent": "SOUSA-2.0-Loop",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        texto = data["choices"][0]["message"]["content"].strip()
        return texto, f"FreeLLMAPI ({FREELLM_MODEL})"


def detectar_modelo_ollama() -> str:
    if OLLAMA_MODEL:
        return OLLAMA_MODEL
    with urllib.request.urlopen(f"{OLLAMA_BASE}/api/tags", timeout=5) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        modelos = data.get("models", [])
        if not modelos:
            raise RuntimeError("Nenhum modelo instalado no Ollama local.")
        return modelos[0]["name"]


def chamar_ollama_local(mensagens: list[dict]) -> tuple[str, str]:
    modelo = detectar_modelo_ollama()
    body = json.dumps({
        "model": modelo,
        "messages": mensagens,
        "stream": False,
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/chat",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        texto = data["message"]["content"].strip()
        return texto, f"Ollama Local ({modelo})"


def gerar_com_fallback(mensagens: list[dict]) -> tuple[str, str]:
    try:
        return chamar_freellmapi(mensagens)
    except Exception as erro_primario:
        log.warning(f"[FALLBACK] FreeLLMAPI falhou ({erro_primario}). Acionando Ollama Local...")
        return chamar_ollama_local(mensagens)


def executar_tarefa(tid: int, tipo: str, dados: dict) -> tuple[Path, Path | None, str]:
    prompt_enxuto = enxugar_contexto(dados.get("prompt", ""))
    if not prompt_enxuto:
        raise ValueError("Prompt vazio no payload da tarefa.")

    mensagens = montar_mensagens(tipo, prompt_enxuto)
    resposta, motor = gerar_com_fallback(mensagens)
    data_hoje = datetime.now().strftime("%Y-%m-%d")

    if tipo == "tecnologia_viva":
        slug = gerar_slug(prompt_enxuto)
        nome_base = f"{data_hoje}_t{tid}_{slug}"
        saida_md = BLOG_MD_DIR / f"{nome_base}.md"
        frontmatter = (
            "---\n"
            f"blog: Tecnologia Viva\n"
            f"pauta: \"{prompt_enxuto.replace('\"', '')}\"\n"
            f"data: {data_hoje}\n"
            f"motor: {motor}\n"
            f"status: rascunho\n"
            "---\n\n"
        )
        conteudo_md = frontmatter + resposta
        saida_md.write_text(conteudo_md, encoding="utf-8")

        # Conversão automática para HTML pronto para o Blogger
        saida_html = BLOG_HTML_DIR / f"{nome_base}.html"
        saida_html.write_text(markdown_para_html(conteudo_md), encoding="utf-8")
        return saida_md, saida_html, motor

    saida = SAIDA_DIR / f"tarefa_{tid}_{tipo}_{int(time.time())}.md"
    cabecalho = f"# Tarefa {tid} | Tipo: {tipo} | Motor: {motor}\n\n"
    saida.write_text(cabecalho + resposta, encoding="utf-8")
    return saida, None, motor


def verificar_saida(arquivo_md: Path, arquivo_html: Path | None, tipo: str) -> bool:
    tamanho_minimo = 300 if tipo == "tecnologia_viva" else 40
    md_ok = arquivo_md.exists() and arquivo_md.stat().st_size > tamanho_minimo
    if tipo == "tecnologia_viva":
        html_ok = arquivo_html is not None and arquivo_html.exists() and arquivo_html.stat().st_size > 200
        return md_ok and html_ok
    return md_ok


def rodar_ciclo() -> bool:
    iniciar_ambiente()
    with sqlite3.connect(DB_PATH) as conn:
        tarefa = conn.execute("""
            SELECT id, tipo, payload, tentativas
            FROM tarefas
            WHERE status = 'pendente'
            ORDER BY id ASC LIMIT 1
        """).fetchone()

        if not tarefa:
            log.info("[STATUS] Fila vazia. Nada pendente nesta rodada.")
            return False

        tid, tipo, payload, tentativas = tarefa
        dados = json.loads(payload)

        try:
            saida_md, saida_html, motor = executar_tarefa(tid, tipo, dados)
            if verificar_saida(saida_md, saida_html, tipo):
                conn.execute(
                    "UPDATE tarefas SET status = 'concluida', motor_usado = ?, ultimo_erro = '' WHERE id = ?",
                    (motor, tid),
                )
                extra_html = f" | HTML: {saida_html}" if saida_html else ""
                log.info(f"[OK] Tarefa {tid} ({tipo}) | Motor: {motor} | MD: {saida_md}{extra_html}")
            else:
                raise ValueError("Arquivo MD ou HTML gerado abaixo do tamanho mínimo.")
        except Exception as erro:
            novas_tentativas = tentativas + 1
            novo_status = "quarentena" if novas_tentativas >= MAX_TENTATIVAS else "pendente"
            conn.execute(
                "UPDATE tarefas SET tentativas = ?, status = ?, ultimo_erro = ? WHERE id = ?",
                (novas_tentativas, novo_status, str(erro), tid),
            )
            log.error(
                f"[ERRO] Tarefa {tid} ({tipo}) | Tentativa {novas_tentativas}/{MAX_TENTATIVAS} | Status: {novo_status} | {erro}"
            )

    return True


def enfileirar_lote(caminho_arquivo: str):
    arq = Path(caminho_arquivo)
    if not arq.exists():
        log.error(f"[LOTE] Arquivo não encontrado: {arq}")
        sys.exit(1)
    linhas = [
        l.strip() for l in arq.read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.strip().startswith("#")
    ]
    if not linhas:
        log.warning(f"[LOTE] Nenhuma pauta válida encontrada em {arq}.")
        return
    for pauta in linhas:
        enfileirar("tecnologia_viva", pauta)
    log.info(f"[LOTE] {len(linhas)} pauta(s) enfileirada(s) a partir de {arq.name}.")


if __name__ == "__main__":
    log.info("=== RODADA INICIADA ===")
    if "--lote" in sys.argv:
        idx = sys.argv.index("--lote")
        if idx + 1 < len(sys.argv):
            enfileirar_lote(sys.argv[idx + 1])
        else:
            log.error("Informe o arquivo de pautas após --lote (ex: --lote pautas.txt).")
            sys.exit(1)
    elif "--pauta" in sys.argv:
        idx = sys.argv.index("--pauta")
        if idx + 1 < len(sys.argv):
            enfileirar("tecnologia_viva", sys.argv[idx + 1])
        else:
            log.error("Informe o texto da pauta após --pauta.")
            sys.exit(1)
    elif "--teste" in sys.argv:
        enfileirar("teste", "Resuma em 3 tópicos curtos como otimizar IA local em 8GB de VRAM.")

    hora_atual = datetime.now().hour
    if 18 <= hora_atual < 20 and "--forcar" not in sys.argv:
        log.info("[PAUSA] Janela de disparo das redes (18h-20h). Processamento adiado para preservar recursos.")
    else:
        while rodar_ciclo():
            time.sleep(2)
    log.info("=== RODADA FINALIZADA ===")


