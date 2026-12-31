import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")
try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

dna.setdefault("agentes", {}).setdefault("agentes_especializados", {})

# Registra Agente de Câmera
dna["agentes"]["agentes_especializados"]["camera_agent"] = {
    "nome": "Agente de Câmera (Olhos Físicos)",
    "arquivo": "utils/camera_agent.py",
    "status": "EXISTENTE_E_OPERANTE",
    "papel": "Ser os olhos físicos do SOUSA IA no mundo real. Suporta câmera do smartphone e webcam Windows.",
    "hierarquia": "Integrado com Observer (olhos digitais) e Sousaileon (braço)",
    "capacidades": [
        "Capturar fotos (smartphone + webcam)",
        "Detectar movimento em tempo real",
        "Ler QR Codes",
        "Listar câmeras disponíveis",
        "Capturar e preparar para análise com LLM"
    ],
    "ambientes_suportados": [
        "Desktop/Windows (webcam USB/IP)",
        "Android/Termux (câmera do smartphone)",
        "Web (pronto para integração futura)"
    ]
}

# Atualiza regra inquebrável
dna.setdefault("regras_inquebraveis", [])
regra_camera = {
    "id": "REGRA_013_OLHOS_FISICOS_INTEGRADOS",
    "descricao": "SOUSA IA deve SEMPRE integrar olhos físicos (câmera) com olhos digitais (Observer) e braço (Sousaileon).",
    "acao_obrigatoria": "Visão Digital + Visão Física → Decisão → Ação via Sousaileon",
    "prioridade": "CRITICA",
    "data_registro": datetime.now().isoformat()
}

if not any(r.get("id") == regra_camera["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_camera)

dna["arquitetura_foss"]["status"] = "OLHOS_FISICOS_E_DIGITAIS_INTEGRADOS"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ Agente de Câmera registrado no DNA.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
