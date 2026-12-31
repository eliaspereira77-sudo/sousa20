import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")

try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {"agentes": {"agentes_especializados": {}}}

# Garante a estrutura de agentes
dna.setdefault("agentes", {})
dna["agentes"].setdefault("agentes_especializados", {})

# ══════════════════════════════════════════════════════════════════════════
# REFINAMENTO DOS 9 AGENTES JÁ EXISTENTES (CONSOLIDAÇÃO NA MEMÓRIA)
# ══════════════════════════════════════════════════════════════════════════
print("[1/3] Refinando e consolidando 9 agentes já existentes na memória...")

agentes_ja_existentes = {
    "agente_juridico": {
        "nome": "Agente Jurídico",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Garantir conformidade legal, analisar contratos, proteger propriedade intelectual e assegurar que todas as operações estejam 100% alinhadas com a legislação.",
        "hierarquia": "Reporta ao SOUSA IA e ao Agente Estrategista",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_mentor": {
        "nome": "Agente Mentor",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Tutorar o Fundador, explicar conceitos complexos com erudição e clareza regional, guiar o processo de aprendizado contínuo do ecossistema.",
        "hierarquia": "Reporta diretamente ao SOUSA IA",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_financeiro": {
        "nome": "Agente Financeiro",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Rastrear receitas, otimizar custos (doutrina Zero Reais), gerenciar fluxos de criptomoedas e e-commerce, gerar relatórios de ROI.",
        "hierarquia": "Reporta ao SOUSA IA e ao Agente Estrategista",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_estrategista": {
        "nome": "Agente Estrategista",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Visão de longo alcance. Analisa tendências de mercado global, planeja a expansão do ecossistema e define metas de crescimento autônomo.",
        "hierarquia": "Reporta diretamente ao SOUSA IA",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_afiliadospro": {
        "nome": "Agente AfiliadosPro",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Otimizar autonomamente marketing de afiliados, e-commerce cross-border e oportunidades de negócio, focando em conversão e escala global.",
        "hierarquia": "Reporta ao Agente Estrategista e Agente Financeiro",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_saber_conhecimento": {
        "nome": "Agente Saber & Conhecimento",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Curador de literatura, cultura nacional e mundial. Garante que o SOUSA IA mantenha sua perspectiva erudita, profunda e intelectualmente rica.",
        "hierarquia": "Reporta ao SOUSA IA e Agente Mentor",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_produtor": {
        "nome": "Agente Produtor (Maestro)",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Coordena e unifica a saída dos agentes de conteúdo (Vídeo, Multiplataforma, Marketplace), garantindo identidade visual e textual consistente.",
        "hierarquia": "Reporta ao Agente Orquestrador",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_ads": {
        "nome": "Agente ADS (ACADÊMICO)",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "EXCLUSIVAMENTE Análise e Desenvolvimento de Sistemas. Atua como cientista da computação, analista, desenvolvedor, engenheiro, arquiteto e designer de software.",
        "regra_inquebravel": "NUNCA relacionado a 'tráfego pago' ou marketing de anúncios. Foco 100% acadêmico e de engenharia de software.",
        "hierarquia": "Reporta ao SOUSA IA e Agente Estúdio Android",
        "data_consolidacao": datetime.now().isoformat()
    },
    "agente_estudio_android": {
        "nome": "Agente Estúdio Android",
        "status": "EXISTENTE_E_OPERANTE",
        "papel": "Mestre do ecossistema mobile. Otimiza scripts para Termux, gerencia compilação de APKs, integrações mobile e garante fluidez total em Android.",
        "hierarquia": "Reporta ao Agente ADS (Acadêmico) e SOUSA IA",
        "data_consolidacao": datetime.now().isoformat()
    }
}

# Consolida os agentes existentes (atualiza status e adiciona timestamp)
for chave, dados in agentes_ja_existentes.items():
    dna["agentes"]["agentes_especializados"][chave] = dados
    print(f"  ✅ {dados['nome']} consolidado na memória.")

print(f"\n  ✅ {len(agentes_ja_existentes)} agentes refinados e consolidados.")

# ══════════════════════════════════════════════════════════════════════════
# ATUALIZAÇÃO DE STATUS
# ══════════════════════════════════════════════════════════════════════════
print("\n[2/3] Atualizando status do ecossistema...")

dna["arquitetura_foss"]["status"] = "ECOSSISTEMA_COM_9_AGENTES_ESPECIALIZADOS_REFINADOS_E_CONSOLIDADOS"
dna["arquitetura_foss"]["ultima_consolidacao"] = datetime.now().isoformat()

# ══════════════════════════════════════════════════════════════════════════
# GRAVAÇÃO SEGURA
# ══════════════════════════════════════════════════════════════════════════
print("[3/3] Gravando DNA com escrita atômica...")

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ DNA atualizado com sucesso.")
except Exception as e:
    print(f"  ❌ ERRO AO SALVAR: {e}")

print("\n" + "="*80)
print("  🟢 REFINAMENTO E CONSOLIDAÇÃO CONCLUÍDOS")
print("  🟢 Os 9 agentes já existentes foram oficialmente reconhecidos na memória.")
print("  🟢 ENGINE FURU PAWÄ!")
print("="*80)
