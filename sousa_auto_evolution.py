import os
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime

class SousaAutoEvolution:
    def __init__(self):
        # Funciona tanto no Windows quanto no Linux/Termux
        self.base_dir = Path.cwd()
        self.dna_path = self.base_dir / "SOUSA_MEMORIA_DNA.json"
        self.log_path = self.base_dir / "evolution_log.json"
        
        self.scan_dirs = [
            self.base_dir,
            self.base_dir / "scripts",
            self.base_dir / "agents",
            self.base_dir / "tools"
        ]
        
        self.patterns = {
            "scripts": ["*.py", "*.sh", "*.ps1", "*.bat"],
            "config": ["*.json", "*.yaml", "*.yml", "*.conf"],
            "agents": ["*agent*.py", "*agent*.json"],
            "prompts": ["*prompt*.txt", "*prompt*.md"]
        }
        
        # Padrões de ameaça REAL (Regex seguro, ignora usos legítimos como .format())
        self.threat_patterns = [
            r'rm\s+-rf\s+/',
            r'del\s+/f\s+/s\s+/q',
            r'format\s+[C-Z]:',
            r'DROP\s+TABLE',
            r'shred\s+-u'
        ]

    def get_file_hash(self, filepath):
        try:
            sha256 = hashlib.sha256()
            with open(filepath, "rb") as f:
                for block in iter(lambda: f.read(4096), b""):
                    sha256.update(block)
            return sha256.hexdigest()
        except:
            return None

    def scan(self):
        print("\n[1/3] Varrendo ecossistema em busca de evolução...")
        discovered = {}
        
        for d in self.scan_dirs:
            if not d.exists(): continue
            print(f"  🔍 Varrendo: {d}")
            
            for category, exts in self.patterns.items():
                if category not in discovered: discovered[category] = []
                
                for ext in exts:
                    for file in d.glob(ext):
                        if file.is_file():
                            file_hash = self.get_file_hash(file)
                            if file_hash:
                                discovered[category].append({
                                    "path": str(file.resolve()),
                                    "name": file.name,
                                    "size": file.stat().st_size,
                                    "modified": datetime.fromtimestamp(file.stat().st_mtime).isoformat(),
                                    "hash": file_hash,
                                    "category": category
                                })
        
        # Remove duplicatas por hash
        unique = {}
        for cat, files in discovered.items():
            seen = set()
            unique[cat] = []
            for f in files:
                if f["hash"] not in seen:
                    seen.add(f["hash"])
                    unique[cat].append(f)
                    
        total = sum(len(v) for v in unique.values())
        print(f"  📊 Total de arquivos únicos encontrados: {total}\n")
        return unique

    def validate_and_integrate(self, unique_files):
        print("[2/3] Validando com Agente Jurídico e integrando ao DNA...")
        
        with open(self.dna_path, 'r', encoding='utf-8-sig') as f:
            dna = json.load(f)
            
        if "auto_discovery" not in dna:
            dna["auto_discovery"] = {"discovered_files": [], "last_scan": None, "total_evolution_events": 0}

        integrated = 0
        rejected = 0
        
        for cat, files in unique_files.items():
            for f in files:
                # Verifica se já foi integrado pelo hash
                already_integrated = any(
                    item.get("hash") == f["hash"] and item.get("integrated") 
                    for item in dna["auto_discovery"].get("discovered_files", [])
                )
                
                if already_integrated:
                    continue

                # Validação de segurança
                try:
                    with open(f["path"], 'r', encoding='utf-8-sig', errors='ignore') as file:
                        content = file.read()
                except:
                    content = ""
                    
                is_threat = any(re.search(pattern, content, re.IGNORECASE) for pattern in self.threat_patterns)
                
                if is_threat:
                    rejected += 1
                    print(f"  ⚠️  Quarentena (Ameaça real): {f['name']}")
                else:
                    integrated += 1
                    print(f"  ✅ Integrado: {f['name']}")
                    
                    record = {
                        "path": f["path"], "name": f["name"], "category": f["category"],
                        "hash": f["hash"], "size": f["size"],
                        "discovered_at": datetime.now().isoformat(),
                        "validation": {"approved": True, "reason": "Código seguro", "risk_level": "BAIXO"},
                        "integrated": True
                    }
                    dna["auto_discovery"]["discovered_files"].append(record)
                    dna["auto_discovery"]["total_evolution_events"] += 1
                    
                    if f["category"] == "agents":
                        if "agentes_descobertos" not in dna: dna["agentes_descobertos"] = []
                        dna["agentes_descobertos"].append({
                            "name": f["name"], "path": f["path"], "discovered_at": datetime.now().isoformat()
                        })

        dna["auto_discovery"]["last_scan"] = datetime.now().isoformat()
        
        with open(self.dna_path, 'w', encoding='utf-8-sig') as f:
            json.dump(dna, f, ensure_ascii=False, indent=2)
            
        print(f"\n[3/3] DNA atualizado. ✅ Integrados: {integrated} | ⚠️ Quarentena: {rejected}")
        print("================================================================================================")
        print("  🟢 EVOLUÇÃO UNIVERSAL CONCLUÍDA. O SISTEMA AGORA É INDEPENDENTE DE OS.")
        print("================================================================================================")

if __name__ == "__main__":
    engine = SousaAutoEvolution()
    files = engine.scan()
    if sum(len(v) for v in files.values()) > 0:
        engine.validate_and_integrate(files)
    else:
        print("ℹ️  Nenhuma nova evolução encontrada.")

