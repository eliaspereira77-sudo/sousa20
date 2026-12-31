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

# Regra 8: Sistema Unificado de Cascatas
regra_unificada = {
    "id": "REGRA_008_SISTEMA_UNIFICADO_CASCATAS",
    "descricao": "Duas cascatas principais operando em harmonia: APIs + Marketplaces",
    "cascata_apis": {
        "nome": "CASCATA_DE_APIS",
        "niveis": 6,
        "hierarquia": [
            "1. CACHE_LOCAL (zero custo, instantâneo)",
            "2. OLLAMA_LOCAL_PEQUENO (zero custo, rápido)",
            "3. OLLAMA_SOUSA_COMPUTER (zero custo, nuvem)",
            "4. FRELLMALPI (bilhões de tokens, máximo poder)",
            "5. APIS_GRATUITAS_EXTERNAS (fallback)",
            "6. FALLBACK_GRACIOSO (notificação)"
        ]
    },
    "cascata_marketplaces": {
        "nome": "CASCATA_DE_MARKETPLACES",
        "niveis": 7,
        "hierarquia": [
            "1. SHOPEE (Brasil, preço competitivo)",
            "2. MERCADO_LIVRE (América Latina, amplo)",
            "3. AMAZON (Global, premium)",
            "4. TIKTOK_SHOP (Global viral, Gen Z)",
            "5. EBAY (Global, colecionáveis)",
            "6. ALIEXPRESS (Global China, dropshipping)",
            "7. CUSTOM_MARKETPLACE (nicho específico)"
        ]
    },
    "logica_roteamento": {
        "tarefa_ia": "CASCATA_DE_APIS",
        "tarefa_comercial": "CASCATA_DE_MARKETPLACES"
    },
    "data_registro": datetime.now().isoformat(),
    "prioridade": "CRITICA"
}

if not any(r.get("id") == regra_unificada["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_unificada)

dna["arquitetura_foss"]["sistema_unificado_cascata"] = {
    "modulo": "utils/cascade_unified.py",
    "cascata_apis": "6 níveis de resiliência para IA",
    "cascata_marketplaces": "7 plataformas para produção comercial",
    "status": "CONSOLIDADO"
}

dna["arquitetura_foss"]["status"] = "CASCATAS_UNIFICADAS_CONSOLIDADAS"

try:
    with open(dna_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    print("  [OK] Sistema Unificado de Cascatas registrado no DNA.")
except Exception as e:
    print(f"  [ERRO] Falha ao salvar: {e}")
