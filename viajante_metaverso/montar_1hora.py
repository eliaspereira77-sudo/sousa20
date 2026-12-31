import json, subprocess
from pathlib import Path

BASE = Path(".")
TIMELINE = BASE / "timeline.json"
CENAS_DIR = BASE / "03_CENAS_PRONTAS"
LISTA_TXT = BASE / "lista_concat.txt"
SAIDA_FINAL = BASE / "04_FINAL" / "viajante_metaverso_bug_piramide_negra.mp4"

dados = json.loads(TIMELINE.read_text(encoding="utf-8-sig"))
linhas = [f"file '{(CENAS_DIR / (c['id'] + '.mp4')).resolve().as_posix()}'" for c in dados["cenas"]]
LISTA_TXT.write_text("\n".join(linhas), encoding="utf-8-sig")
SAIDA_FINAL.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(LISTA_TXT),"-c","copy",str(SAIDA_FINAL)], check=True)
print(f"Concluído! Salvo em: {SAIDA_FINAL}")
