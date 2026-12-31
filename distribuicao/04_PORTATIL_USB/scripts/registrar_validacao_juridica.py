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

regra_validacao_juridica = {
    "id": "REGRA_024_VALIDACAO_JURIDICA_OBRIGATORIA",
    "descricao": "Nenhuma obra literária ou conteúdo pode ser publicado sem o Parecer de Aprovação explícito do Agente Jurídico.",
    "fluxo_obrigatorio": [
        "1. Amanuense finaliza o rascunho.",
        "2. Filtro de Voz aplica autoria de Elias Pereira de Sousa e remove rastros de IA.",
        "3. Agente Jurídico executa Due Diligence (PI, Riscos Civis, ToS, LGPD).",
        "4. SE 'APROVADO': Prossegue para formatação e publicação.",
        "5. SE 'REPROVADO': Bloqueia a publicação e devolve ao Amanuense com relatório de correções."
    ],
    "autoridade": "O Parecer do Agente Jurídico é vinculante. O sistema de publicação (LiteraryPublishing) REJEITA qualquer arquivo sem o hash de aprovação deste agente.",
    "prioridade": "SUPREMA",
    "data_registro": datetime.now().isoformat()
}

dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") != "REGRA_024_VALIDACAO_JURIDICA_OBRIGATORIA"]
dna["regras_inquebraveis"].append(regra_validacao_juridica)

dna["arquitetura_foss"]["status"] = "VALIDACAO_JURIDICA_OBRIGATORIA_ATIVA"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_024 (Validação Jurídica Obrigatória) registrada como lei suprema.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
