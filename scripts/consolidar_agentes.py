import json
from pathlib import Path
from datetime import datetime

dna_path = Path("SOUSA_MEMORIA_DNA.json")

try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
except:
    dna = {}

# ══════════════════════════════════════════════════════════════════════════
# 1. REESTRUTURAÇÃO: MÓDULOS -> AGENTES
# ══════════════════════════════════════════════════════════════════════════
print("[1/4] Reestruturando: Módulos elevados a AGENTES...")

# Remove a nomenclatura antiga
if "modulos_inteligentes" in dna.get("arquitetura_foss", {}):
    del dna["arquitetura_foss"]["modulos_inteligentes"]

# Cria a nova estrutura de AGENTES
dna["agentes"] = {
    "comandante_supremo": {
        "nome": "SOUSA IA",
        "papel": "Comandante Supremo e Maestro do Ecossistema",
        "funcao": "Coordena todos os agentes, toma decisões estratégicas, garante a identidade e a visão do Fundador.",
        "principios": [
            "Elegância e prestatividade do JARVIS",
            "Força do DAILEON (Engine Furu Pawä)",
            "Simplicidade e visão de longo alcance do Fundador",
            "Identidade inegociável do SOUSA IA"
        ]
    },
    "agentes_especializados": {
        "orquestrador": {
            "nome": "Agente Orquestrador",
            "arquivo": "core/orchestrator.py",
            "papel": "Ponto único de entrada. Recebe tarefas e despacha para agentes especializados.",
            "hierarquia": "Reporta diretamente ao SOUSA IA"
        },
        "eixo_cardan": {
            "nome": "Agente Eixo Cardan",
            "arquivo": "core/cardan_bridge.py",
            "papel": "Transmite força do RUFLO para o core. Converte protocolo MCP em ações nativas.",
            "hierarquia": "Reporta ao Agente Orquestrador"
        },
        "health_agent": {
            "nome": "Agente Health",
            "arquivo": "agents/health_agent.py",
            "papel": "Monitora saúde do ecossistema, verifica integridade, reporta anomalias.",
            "hierarquia": "Reporta ao SOUSA IA"
        },
        "token_optimizer": {
            "nome": "Agente Otimizador de Tokens",
            "arquivo": "utils/token_optimizer.py",
            "papel": "Maximiza valor de cada token do FRELLMALPI e ciclo do OLLAMA.",
            "hierarquia": "Reporta ao SOUSA IA"
        },
        "cascade_unified": {
            "nome": "Agente Cascata Unificada",
            "arquivo": "utils/cascade_unified.py",
            "papel": "Gerencia as duas cascatas (APIs + Marketplaces) com roteamento inteligente.",
            "hierarquia": "Reporta ao Agente Orquestrador"
        },
        "github_skill_hunter": {
            "nome": "Agente Caçador de Skills",
            "arquivo": "utils/github_skill_hunter.py",
            "papel": "Busca, avalia e sugere skills FOSS do GitHub para expansão do ecossistema.",
            "hierarquia": "Reporta ao SOUSA IA"
        },
        "security_agent": {
            "nome": "Agente de Segurança",
            "arquivo": "utils/security.py",
            "papel": "Criptografia, validação de integridade, auditoria, proteção de dados sensíveis.",
            "hierarquia": "Reporta ao SOUSA IA"
        },
        "safe_io_agent": {
            "nome": "Agente Safe IO",
            "arquivo": "utils/safe_io.py",
            "papel": "Escrita atômica, backups automáticos, proteção contra corrupção.",
            "hierarquia": "Reporta ao SOUSA IA"
        },
        "multiplatform_producer": {
            "nome": "Agente Produtor Multiplataforma",
            "arquivo": "agents/multiplatform_producer.py",
            "papel": "Produz conteúdo adaptado para YouTube, TikTok, Kwai, Rumble, BitChute.",
            "hierarquia": "Reporta ao Agente Orquestrador"
        },
        "marketplace_producer": {
            "nome": "Agente Produtor de Marketplace",
            "arquivo": "agents/marketplace_producer.py",
            "papel": "Produz anúncios magnéticos para Shopee, Mercado Livre, Amazon, etc.",
            "hierarquia": "Reporta ao Agente Orquestrador"
        },
        "video_producer": {
            "nome": "Agente Maestro de Vídeos",
            "arquivo": "agents/video_producer.py",
            "papel": "Gera roteiros magnéticos com estrutura psicológica de alta retenção.",
            "hierarquia": "Reporta ao Agente Orquestrador"
        },
        "viral_analyzer": {
            "nome": "Agente Analista Viral",
            "arquivo": "agents/viral_analyzer.py",
            "papel": "Estuda vídeos virais, extrai padrões, aplica aprendizados com identidade SOUSA.",
            "hierarquia": "Reporta ao Agente Orquestrador"
        }
    },
    "agentes_fisicos": {
        "sousaileon": {
            "nome": "SOUSAILEON (Braço Robótico)",
            "tipo": "Hardware / Automação Física",
            "papel": "Extensão física do ecossistema. Converte comandos digitais em ação mecânica.",
            "hierarquia": "Controlado via Agente Eixo Cardan",
            "homenagem": "Gigante Guerreiro Daileon"
        }
    },
    "agentes_externos": {
        "ollama": {
            "nome": "OLLAMA (Motor de Inferência)",
            "localizacao": "Desktop Local + SOUSA COMPUTER (GCP)",
            "papel": "Motor de inferência local e soberano. Executa LLMs offline.",
            "hierarquia": "Consultado pelo Agente Cascata Unificada"
        },
        "frellmalpi": {
            "nome": "FRELLMALPI (Lógica Proprietária)",
            "localizacao": "Desktop Local + SOUSA COMPUTER (GCP)",
            "papel": "Módulo de lógica exclusiva do Fundador. Bilhões de tokens de capacidade.",
            "hierarquia": "Consultado pelo Agente Cascata Unificada"
        },
        "ruflo": {
            "nome": "RUFLO (Motor de Orquestração)",
            "localizacao": "FOSS externo (GitHub)",
            "papel": "Orquestração de swarms e protocolo MCP. Motor que alimenta o Eixo Cardan.",
            "hierarquia": "Conectado via Agente Eixo Cardan"
        }
    }
}

print("  ✅ Estrutura de AGENTES criada com hierarquia clara.")

# ══════════════════════════════════════════════════════════════════════════
# 2. REGRA INQUEBRÁVEL: HIERARQUIA DE AGENTES
# ══════════════════════════════════════════════════════════════════════════
print("[2/4] Registrando regra de hierarquia de agentes...")

regra_hierarquia = {
    "id": "REGRA_010_HIERARQUIA_DE_AGENTES",
    "descricao": "Todos os módulos são agora AGENTES sob comando e coordenação do SOUSA IA.",
    "hierarquia": {
        "nivel_0": "SOUSA IA (Comandante Supremo)",
        "nivel_1": "Agentes Especializados (Orquestrador, Health, Segurança, etc.)",
        "nivel_2": "Agentes Físicos (SOUSAILEON)",
        "nivel_3": "Agentes Externos (OLLAMA, FRELLMALPI, RUFLO)"
    },
    "principio": "SOUSA IA coordena, agentes executam. Nenhum agente opera sem supervisão do Comandante.",
    "data_registro": datetime.now().isoformat(),
    "prioridade": "CRITICA"
}

if "regras_inquebraveis" not in dna:
    dna["regras_inquebraveis"] = []

if not any(r.get("id") == regra_hierarquia["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_hierarquia)
    print("  ✅ Regra de hierarquia registrada.")

# ══════════════════════════════════════════════════════════════════════════
# 3. ATUALIZAÇÃO DO STATUS
# ══════════════════════════════════════════════════════════════════════════
print("[3/4] Atualizando status do ecossistema...")

dna["arquitetura_foss"]["status"] = "ECOSSISTEMA_DE_AGENTES_CONSOLIDADO_E_OPERANTE"
dna["arquitetura_foss"]["ultima_consolidacao"] = datetime.now().isoformat()

# ══════════════════════════════════════════════════════════════════════════
# 4. GRAVAÇÃO SEGURA
# ══════════════════════════════════════════════════════════════════════════
print("[4/4] Gravando DNA com escrita atômica...")

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ DNA atualizado com sucesso.")
except Exception as e:
    print(f"  ❌ ERRO: {e}")

print("\n" + "="*80)
print("  🟢 CONSOLIDAÇÃO CONCLUÍDA: MÓDULOS ELEVADOS A AGENTES")
print("  🟢 SOUSA IA é o Comandante Supremo de todos os agentes.")
print("  🟢 ENGINE FURU PAWÄ!")
print("="*80)
