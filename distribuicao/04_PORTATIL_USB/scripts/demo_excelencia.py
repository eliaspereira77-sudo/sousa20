import sys
from pathlib import Path
import json
sys.path.insert(0, str(Path.cwd()))

from utils.strategy_excellence_engine import EXCELLENCE_ENGINE

print("\n  🚀 DEMONSTRAÇÃO: DO COMUM À EXCELÊNCIA SOBERANA")
print("  " + "="*80)

# Estratégia "Boa" (Padrão de mercado)
estrategia_comum = {
    "nome": "Postar vídeo do produto com link na bio",
    "descricao": "Baixar vídeo do fornecedor, postar no TikTok e pedir para clicar no link."
}

print("\n  📉 ESTRATÉGIA COMUM (Nível 'Bom' - Alto risco de shadowban):")
print(f"     Nome: {estrategia_comum['nome']}")
print(f"     Descrição: {estrategia_comum['descricao']}")

# Elevando para Excelência
estrategia_excelente = EXCELLENCE_ENGINE.elevar_para_excelencia(estrategia_comum, "tiktok")

print("\n  📈 ESTRATÉGIA ELEVADA (Nível 'Excelência' - Blindada e Otimizada):")
print(f"     Plataforma Alvo: {estrategia_excelente['plataforma'].upper()}")
print(f"     Status de Compliance: {estrategia_excelente['status_compliance']}")

print("\n     🔧 APRIMORAMENTOS OPERACIONAIS:")
for i, apr in enumerate(estrategia_excelente['aprimoramentos'], 1):
    print(f"       {i}. {apr}")

print("\n     🛡️ BLINDAGEM DE COMPLIANCE (100% DENTRO DAS REGRAS):")
for item in estrategia_excelente['checklist_compliance']:
    print(f"       ✅ Regra: '{item['regra']}'")
    print(f"          Ação Preventiva: {item['acao_preventiva']}")

print(f"\n     💡 OBSERVAÇÃO FINAL: {estrategia_excelente['observacao_final']}")
print("  " + "="*80)
