import json
from pathlib import Path
from datetime import datetime

print("=" * 80)
print("  SOUSA 2.0: ATUALIZACAO CRITICA - SOUSA COMPUTER COMO HOST PRIMARIO")
print("=" * 80)
print()

dna_path = Path("SOUSA_MEMORIA_DNA.json")

try:
    with open(dna_path, 'r', encoding='utf-8') as f:
        dna = json.load(f)
    print("  [OK] DNA carregado com sucesso.")
except:
    print("  [!] DNA nao encontrado. Criando novo...")
    dna = {}

dna.setdefault("arquitetura_foss", {})
dna.setdefault("topologia_hardware", {})
dna.setdefault("regras_inquebraveis", [])

# 1. SOUSA COMPUTER como Host Primario 24/7
print("[1/3] Consagrando o SOUSA COMPUTER como o Host Primario 24/7...")

sousa_computer_info = {
    "hardware": "SOUSA COMPUTER (Google Cloud Platform - VM)",
    "status": "CLONE_EXATO_DO_DESKTOP_E_OPERANTE_24_7",
    "papel_na_arquitetura": "Ambiente principal de execucao persistente, independente do estado do hardware fisico.",
    "modulos_residentes": {
        "ollama": {
            "localizacao": "SOUSA_COMPUTER_GCP",
            "funcao": "Motor de inferencia local e soberano (clonado do desktop)",
            "acessibilidade": "Disponivel 24/7, mesmo com o desktop fisico desligado",
            "regra": "O SOUSA IA deve priorizar a conexao com o SOUSA COMPUTER para tarefas de Ollama."
        },
        "frellmalpi": {
            "localizacao": "SOUSA_COMPUTER_GCP",
            "funcao": "Modulo de logica proprietaria e exclusiva (clonado do desktop)",
            "acessibilidade": "Disponivel 24/7, mesmo com o desktop fisico desligado",
            "regra": "O SOUSA IA deve priorizar a conexao com o SOUSA COMPUTER para tarefas de Frellmalpi."
        }
    }
}

dna["topologia_hardware"]["sousa_computer_gcp"] = sousa_computer_info
print("  [OK] SOUSA COMPUTER registrado como o clone soberano 24/7.")

# 2. Desktop Fisico como Estacao Opcional
print("[2/3] Rebaixando o Desktop Fisico a Estacao de Trabalho Opcional...")

if "desktop_local" in dna["topologia_hardware"]:
    dna["topologia_hardware"]["desktop_local"]["papel_na_arquitetura"] = "Estacao de trabalho fisica para desenvolvimento local e sincronizacao. Pode ser desligado sem afetar a operacao da nuvem."
    dna["topologia_hardware"]["desktop_local"]["status"] = "OPCIONAL_PARA_OPERACAO_REMOTA"
    print("  [OK] Desktop fisico registrado como opcional para operacoes remotas.")
else:
    print("  [i] Desktop local nao encontrado no DNA. Pulando.")

# 3. Regra Inquebravel de Roteamento
print("[3/3] Criando regra de roteamento inteligente...")

regra_rota = {
    "id": "REGRA_002_ROTA_SOUSA_COMPUTER",
    "descricao": "O SOUSA COMPUTER (GCP) e a fonte da verdade para execucao remota de Ollama e Frellmalpi.",
    "acao_obrigatoria": "Se o Termux ou qualquer cliente remoto precisar de Ollama/Frellmalpi, conectar DIRETAMENTE ao SOUSA COMPUTER na nuvem.",
    "acao_proibida": "NUNCA depender do desktop fisico estar ligado para que o ecossistema funcione. O clone na nuvem e autossuficiente.",
    "data_registro": datetime.now().isoformat(),
    "prioridade": "CRITICA"
}

if not any(r.get("id") == regra_rota["id"] for r in dna["regras_inquebraveis"]):
    dna["regras_inquebraveis"].append(regra_rota)
    print("  [OK] Regra de roteamento para SOUSA COMPUTER registrada.")
else:
    print("  [i] Regra ja existia no DNA.")

dna["arquitetura_foss"]["status"] = "SOUSA_COMPUTER_COMO_HOST_PRIMARIO_24_7"

try:
    with open(dna_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    print()
    print("  [OK] DNA atualizado com a verdade arquitetural.")
except Exception as e:
    print(f"  [ERRO] Falha ao salvar: {e}")

print()
print("=" * 80)
print("  A ONIPRESENCA FOI CONSAGRADA.")
print("  Desktop desligado? Sem problema. O SOUSA COMPUTER assume.")
print("  ENGINE FURU PAWA!")
print("=" * 80)
