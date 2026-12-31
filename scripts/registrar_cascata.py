import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")

try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

dna.setdefault("regras_inquebraveis", [])
dna.setdefault("arquitetura_foss", {})

# Regra 6: Cascata de APIs
regra_cascata = {
    "id": "REGRA_006_CASCATA_DE_APIS",
    "descricao": "Sistema de fallback inteligente que garante resiliência e eficiência máxima.",
    "hierarquia": [
        "Nível 1: CACHE LOCAL (zero custo, instantâneo)",
        "Nível 2: OLLAMA LOCAL - modelo pequeno (custo zero, rápido)",
        "Nível 3: OLLAMA SOUSA COMPUTER - modelo médio (custo zero, nuvem)",
        "Nível 4: FRELLMALPI - bilhões de tokens (máximo poder)",
        "Nível 5: APIs GRATUITAS EXTERNAS (Hugging Face, Groq free tier)",
        "Nível 6: FALLBACK GRACIOSO (adiar ou notificar Fundador)"
    ],
    "logica_roteamento": {
        "tarefa_simples_urgente": "CACHE ou OLLAMA_LOCAL_PEQUENO",
        "tarefa_simples_normal": "CACHE_LOCAL",
        "tarefa_complexa_urgente": "FRELLMALPI",
        "tarefa_complexa_normal": "OLLAMA_SOUSA_COMPUTER",
        "tarefa_media": "OLLAMA_LOCAL_PEQUENO",
        "fallback": "FALLBACK_GRACIOSO"
    },
    "metricas_obrigatorias": [
        "Taxa de sucesso por nível",
        "Tempo de resposta por nível",
        "Custo por nível",
        "Frequência de fallback",
        "ROI por nível"
    ],
    "data_registro": datetime.now().isoformat(),
    "prioridade": "CRITICA"
}

# Regra 7: Integração Cascata + Otimizador
regra_integracao = {
    "id": "REGRA_007_INTEGRACAO_CASCATA_OTIMIZADOR",
    "descricao": "Toda tarefa deve passar pelo otimizador antes de entrar na cascata.",
    "fluxo_obrigatorio": [
        "1. Otimizar prompt (remover redundâncias)",
        "2. Selecionar nível ideal da cascata",
        "3. Executar com fallback automático",
        "4. Calcular ROI",
        "5. Registrar métricas"
    ],
    "data_registro": datetime.now().isoformat(),
    "prioridade": "CRITICA"
}

# Adiciona regras se não existirem
for regra in [regra_cascata, regra_integracao]:
    if not any(r.get("id") == regra["id"] for r in dna["regras_inquebraveis"]):
        dna["regras_inquebraveis"].append(regra)

# Atualiza módulos
dna["arquitetura_foss"]["modulos_inteligentes"] = {
    "api_cascade": "utils/api_cascade.py",
    "token_optimizer": "utils/token_optimizer.py",
    "cascade_optimizer": "utils/cascade_optimizer.py"
}

dna["arquitetura_foss"]["status"] = "CASCATA_DE_APIS_CONSOLIDADA"

try:
    with open(dna_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    print("  [OK] Regras de Cascata registradas no DNA.")
except Exception as e:
    print(f"  [ERRO] Falha ao salvar: {e}")
