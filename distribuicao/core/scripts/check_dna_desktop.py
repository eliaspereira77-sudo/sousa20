import json
import hashlib
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")

try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
    
    # Calcula hash do DNA
    with open(dna_path, 'rb') as f:
        hash_dna = hashlib.sha256(f.read()).hexdigest()
    
    # Extrai informações críticas
    status = dna.get("arquitetura_foss", {}).get("status", "DESCONHECIDO")
    total_agentes = len(dna.get("agentes", {}).get("agentes_especializados", {}))
    total_regras = len(dna.get("regras_inquebraveis", []))
    ultima_consolidacao = dna.get("arquitetura_foss", {}).get("ultima_consolidacao", "N/A")
    
    resultado = {
        "ambiente": "DESKTOP",
        "timestamp": datetime.now().isoformat(),
        "hash_dna": hash_dna,
        "status": status,
        "total_agentes": total_agentes,
        "total_regras": total_regras,
        "ultima_consolidacao": ultima_consolidacao,
        "dna_valido": True
    }
    
    print(f"  ✅ DNA local válido")
    print(f"     Hash: {hash_dna[:16]}...")
    print(f"     Status: {status}")
    print(f"     Agentes: {total_agentes}")
    print(f"     Regras: {total_regras}")
    
    # Salva resultado para comparação
    with open("data/desktop_dna_check.json", 'w', encoding='utf-8') as f:
        json.dump(resultado, f, indent=4, ensure_ascii=False)
    
except Exception as e:
    print(f"  ❌ ERRO: {e}")
    resultado = {"ambiente": "DESKTOP", "dna_valido": False, "erro": str(e)}
