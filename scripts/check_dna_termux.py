import json
import hashlib
from pathlib import Path
from datetime import datetime

# Tenta encontrar o DNA em locais comuns do Termux
dna_paths = [
    Path.home() / "SOUSA_2.0_PRODUCAO" / "SOUSA_MEMORIA_DNA.json",
    Path.home() / "sousa20" / "SOUSA_MEMORIA_DNA.json",
    Path("/sdcard/SOUSA_2.0_PRODUCAO/SOUSA_MEMORIA_DNA.json")
]

dna_path = None
for p in dna_paths:
    if p.exists():
        dna_path = p
        break

if not dna_path:
    print("  ❌ DNA não encontrado no Termux")
    resultado = {"ambiente": "TERMUX", "dna_valido": False, "erro": "DNA não encontrado"}
else:
    try:
        with open(dna_path, 'r', encoding='utf-8') as f:
            dna = json.load(f)
        
        with open(dna_path, 'rb') as f:
            hash_dna = hashlib.sha256(f.read()).hexdigest()
        
        status = dna.get("arquitetura_foss", {}).get("status", "DESCONHECIDO")
        total_agentes = len(dna.get("agentes", {}).get("agentes_especializados", {}))
        total_regras = len(dna.get("regras_inquebraveis", []))
        
        resultado = {
            "ambiente": "TERMUX",
            "timestamp": datetime.now().isoformat(),
            "hash_dna": hash_dna,
            "status": status,
            "total_agentes": total_agentes,
            "total_regras": total_regras,
            "dna_valido": True
        }
        
        print(f"  ✅ DNA do Termux válido")
        print(f"     Hash: {hash_dna[:16]}...")
        print(f"     Status: {status}")
        print(f"     Agentes: {total_agentes}")
        print(f"     Regras: {total_regras}")
        
        # Salva resultado
        Path("data").mkdir(exist_ok=True)
        with open("data/termux_dna_check.json", 'w', encoding='utf-8') as f:
            json.dump(resultado, f, indent=4, ensure_ascii=False)
        
    except Exception as e:
        print(f"  ❌ ERRO: {e}")
        resultado = {"ambiente": "TERMUX", "dna_valido": False, "erro": str(e)}
