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

regra_0800 = {
    "id": "REGRA_015_CUSTO_ZERO_ABSOLUTO",
    "descricao": "SOUSA 2.0 opera com custo ZERO absoluto (0800) até gerar receita própria comprovada.",
    "bloqueio_total": {
        "status": "ATIVO",
        "condicao_desbloqueio": "Receita própria comprovada registrada via ZERO_COST_GUARDIAN.registrar_receita_propria()",
        "limite_pos_receita": "10% da receita total, máximo R$ 100,00 mensais"
    },
    "servicos_gratuitos_permitidos": [
        "ollama_local",
        "frellmalpi_local",
        "google_drive_5tb",
        "google_colab_free",
        "github_free",
        "huggingface_free",
        "groq_free_tier",
        "openrouter_free",
        "termux_android",
        "python_foss",
        "opencv_foss",
        "rclone_foss"
    ],
    "comportamento_obrigatorio": [
        "QUALQUER tentativa de gasto deve passar pelo ZERO_COST_GUARDIAN",
        "Se não há receita própria: BLOQUEAR e sugerir alternativa gratuita",
        "Se há receita própria: permitir até 10% da receita (máx R$100/mês)",
        "Registrar todas as tentativas de gasto bloqueadas em data/gastos_bloqueados.json",
        "Integrar com Gatekeeper: gastos não autorizados vão para fila do Fundador (0.1%)"
    ],
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

# Remove regra antiga se existir e adiciona a nova
dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") != "REGRA_015_CUSTO_ZERO_ABSOLUTO"]
dna["regras_inquebraveis"].append(regra_0800)

dna["arquitetura_foss"]["status"] = "CUSTO_ZERO_ABSOLUTO_BLINDADO"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_015 (Custo Zero Absoluto) registrada como norma suprema.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
