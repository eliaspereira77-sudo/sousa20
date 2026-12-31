#!/usr/bin/env python3
"""SOUSA IA — A+B+C Ativados"""
import sys
from datetime import datetime

try:
    from cofre import buscar_chave, buscar_endereco
except ImportError:
    print("🔴 Cofre não encontrado")
    sys.exit(1)

from openai import OpenAI
client = OpenAI(
    base_url=buscar_endereco("freeellmapi"),
    api_key=buscar_chave("freeellmapi")
)

DADOS = {
    "oee": {"disp":98, "perf":92, "qual":100, "geral":90},
    "demandas": [
        ("Comando Central", "Ativo ✅", 100),
        ("9 Agentes", "Ocioso ⏸️", 40),
        ("Nova Demanda", "Aguardando ⏳", 0),
        ("Sincronizar Drive", "Pronto ✅", 100),
        ("Chat SOUSA", "Operacional ✅", 100),
        ("Percepção", "Ativa ✅", 100),
        ("Failover", "Total ✅", 100)
    ],
    "agentes": ["Jurídico","Produtor","Estrategista","Saber","ADS","Android","AFILIADOSPRO","Financeiro","Mentor"],
    "cascata": {"nos":9, "estab":100}
}

def interpretar(txt):
    t = txt.lower()
    if any(p in t for p in ["oee","eficiência","desempenho"]): return "oee"
    if any(p in t for p in ["demanda","produção","saúde"]): return "demandas"
    if any(p in t for p in ["agente","equipe"]): return "agentes"
    if any(p in t for p in ["cascata","failover"]): return "cascata"
    if any(p in t for p in ["resumo","geral","status"]): return "geral"
    return "conversa"

def resposta(tipo):
    if tipo == "oee":
        o = DADOS["oee"]
        return f"""📊 OEE — {o['geral']}%
• Disponibilidade: {o['disp']}%
• Desempenho:      {o['perf']}%
• Qualidade:       {o['qual']}%
• OEE Geral:       {o['geral']}%"""
    if tipo == "demandas":
        linhas = "\n".join(f"• {n:<22} {s} ({p}%)" for n,s,p in DADOS["demandas"])
        return f"📋 DEMANDAS\n\n{linhas}"
    if tipo == "agentes":
        return f"👥 9 AGENTES\n\n{', '.join(DADOS['agentes'])}"
    if tipo == "cascata":
        c = DADOS["cascata"]
        return f"""🛡️ CASCADA
• Nós:          {c['nos']}
• Estabilidade: {c['estab']}%
• Zero Downtime ✅"""
    if tipo == "geral":
        return f"""🧠 PANORAMA GERAL
• OEE:          {DADOS['oee']['geral']}%
• Agentes:      9 em preparação
• Cascata:      100% estável
• Interação:    ✅ Ativa"""
    return None

print("="*50)
print("  SOUSA IA — Ativa")
print(f"  {datetime.now().strftime('%H:%M')}")
print("="*50)

while True:
    try:
        cmd = input("\nSOUSA > ").strip()
        if cmd.lower() in ["sair","fim","encerrar"]:
            print("🛡️ Encerrado")
            break
        if not cmd: continue

        tipo = interpretar(cmd)
        print(f"↳ Reconhecido")

        res = resposta(tipo)
        if res:
            print(f"\n{res}")
        else:
            print("↳ Consultando...")
            r = client.chat.completions.create(
                model="auto",
                messages=[
                    {"role":"system","content":"Tu és SOUSA IA — Comando Central. Responde direto e preciso."},
                    {"role":"user","content":cmd}
                ]
            )
            print(f"\n{r.choices[0].message.content}")
    except KeyboardInterrupt:
        print("\n🛡️ Encerrado")
        break
    except Exception as e:
        print(f"🔴 {e}")
