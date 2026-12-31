"""
SOUSA 2.0 - Agente de Consolidação da Memória Algorítmica
Função: Revisar, refinar e parafusar as integrações FOSS (Ruflo, OpenManus, OmniRoute, Cardan)
"""
import os
import json
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

logger = setup_logger("ConsolidadorAlgoritmico")

class Consolidador:
    def __init__(self):
        self.dna_path = Path("SOUSA_MEMORIA_DNA.json")
        self.cofre_path = Path("SOUSA_COFRE_CHAVES.json")
        self.projeto_root = Path.cwd()

    def revisar_integracoes_foss(self):
        logger.info("Iniciando revisão das integrações FOSS adaptadas...")
        modulos = ["ruflo", "openmanus", "omniroute", "cardan"]
        status_integracao = {}
        
        for mod in modulos:
            # Busca adaptada (case-insensitive)
            pastas = [p for p in self.projeto_root.iterdir() if p.is_dir() and mod.lower() in p.name.lower()]
            if pastas:
                pasta_real = pastas[0]
                status_integracao[mod] = {
                    "status": "LOCALIZADO",
                    "caminho": str(pasta_real),
                    "adaptado": True # Flag que indica que o SOUSA IA reconhece a adaptação prévia do Fundador
                }
                logger.info(f"Módulo {mod} localizado e marcado como adaptado em: {pasta_real}")
            else:
                status_integracao[mod] = {"status": "AUSENTE", "caminho": None, "adaptado": False}
                
        return status_integracao

    def parafusar_no_core(self, status_integracoes):
        """Simula o 'parafusar' das conexões no core do sistema."""
        logger.info("Parafusando integrações no core do SOUSA 2.0...")
        
        # Atualiza o DNA com o status da consolidação
        try:
            with open(self.dna_path, 'r', encoding='utf-8') as f:
                dna = json.load(f)
        except:
            dna = {"arquitetura_foss": {}}
            
        dna["arquitetura_foss"]["revisao_arquitetural"] = {
            "data": datetime.now().isoformat(),
            "modulos_revisados": status_integracoes,
            "principio": "Carga Zero: O sistema consolida e refina a sincronização autonomamente",
            "status": "EM_PROGRESSO"
        }
        
        with open(self.dna_path, 'w', encoding='utf-8') as f:
            json.dump(dna, f, indent=4, ensure_ascii=False)
            
        return "✅ Memória algorítmica atualizada. Integrações mapeadas para refinamento."

if __name__ == "__main__":
    agente = Consolidador()
    print("\n" + "="*70)
    print("  🔧 REVISÃO DA MEMÓRIA ALGORÍTMICA EM ANDAMENTO")
    print("="*70)
    
    status = agente.revisar_integracoes_foss()
    print("\n📊 Status dos Módulos FOSS Adaptados:")
    for mod, info in status.items():
        emoji = "✅" if info["status"] == "LOCALIZADO" else "❌"
        print(f"   {emoji} {mod.upper()}: {info['status']} (Adaptado: {info['adaptado']})")
        
    print("\n⚙️ Parafusando no Core...")
    msg = agente.parafusar_no_core(status)
    print(msg)
    print("="*70 + "\n")
