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

lei_suprema_juridica = {
    "id": "REGRA_025_LEI_SUPREMA_VALIDACAO_JURIDICA_UNIVERSAL",
    "descricao": "TODA e QUALQUER produção do SOUSA 2.0 deve ser validada e blindada pelo Agente Jurídico antes de qualquer ação externa. ZERO EXCEÇÕES.",
    "escopo_total": [
        "Livros e obras literárias",
        "Vídeos e roteiros (YouTube, TikTok, Kwai, Rumble)",
        "Posts e conteúdo para redes sociais",
        "Anúncios e copy de marketplace (Shopee, ML, Amazon)",
        "Estratégias de trading e criptoativos",
        "Campanhas de afiliados",
        "Código e scripts publicados externamente (GitHub, etc.)",
        "Qualquer outro conteúdo que saia do ecossistema interno"
    ],
    "mecanismo_de_bloqueio": "O Orquestrador DEVE verificar o hash de aprovação jurídica (LEGAL_GATEKEEPER.verificar_hash_aprovacao) antes de executar qualquer ação externa. Se o hash for inválido ou inexistente, a ação é BLOQUEADA automaticamente.",
    "autoridade": "O Parecer do Agente Jurídico é VINCULANTE e INAPELÁVEL dentro do ecossistema. Apenas o Fundador pode sobrepor um parecer, e apenas de forma explícita e registrada.",
    "auditorias_obrigatorias": [
        "Propriedade Intelectual (anti-plágio, anti-IA)",
        "Riscos Civis e Penais (difamação, promessas fraudulentas)",
        "LGPD (proteção de dados pessoais)",
        "Conformidade com ToS da plataforma de destino",
        "Auditoria específica por tipo de produção"
    ],
    "prioridade": "SUPREMA_ABSOLUTA",
    "data_registro": datetime.now().isoformat()
}

# Remove regras anteriores sobre validação jurídica e substitui pela Lei Suprema
dna["regras_inquebraveis"] = [r for r in dna["regras_inquebraveis"] if r.get("id") not in ["REGRA_023_CONFORMIDADE_LEGAL_E_NORMATIVA_LITERARIA", "REGRA_024_VALIDACAO_JURIDICA_OBRIGATORIA", "REGRA_025_LEI_SUPREMA_VALIDACAO_JURIDICA_UNIVERSAL"]]
dna["regras_inquebraveis"].append(lei_suprema_juridica)

# Atualiza Agente Jurídico
dna.setdefault("agentes", {}).setdefault("agentes_especializados", {})
if "agente_juridico" in dna["agentes"]["agentes_especializados"]:
    dna["agentes"]["agentes_especializados"]["agente_juridico"]["papel"] = (
        "Gatekeeper Jurídico Universal. Valida e blinda TODA produção do SOUSA 2.0 "
        "(livros, vídeos, posts, anúncios, trading, afiliados, código) antes de qualquer ação externa. "
        "Seu parecer é VINCULANTE e INAPELÁVEL. Autoria protegida: Elias Pereira de Sousa."
    )
    dna["agentes"]["agentes_especializados"]["agente_juridico"]["modulo"] = "utils/legal_gatekeeper_universal.py"

dna["arquitetura_foss"]["status"] = "LEI_SUPREMA_VALIDACAO_JURIDICA_UNIVERSAL_ATIVA"

try:
    temp_path = dna_path.with_suffix('.json.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=4, ensure_ascii=False)
    temp_path.replace(dna_path)
    print("  ✅ REGRA_025 (Lei Suprema Absoluta) registrada no DNA.")
except Exception as e:
    print(f"  ❌ Erro: {e}")
