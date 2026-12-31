#!/bin/bash
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo -e "${CYAN}  🦁 INSTALADOR SOUSA 2.0 — Holding Familiar Sousa${NC}"
echo -e "${CYAN}  Fundador: Elias Pereira de Sousa${NC}"
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo ""

if [ ! -d "/data/data/com.termux" ]; then
    echo -e "${RED}  ❌ ERRO: Exclusivo para Termux (Android)${NC}"
    exit 1
fi

echo -e "${YELLOW}[1/5] Verificando dependências...${NC}"
command -v python3 >/dev/null || pkg install python -y
command -v rclone >/dev/null || pkg install rclone -y
echo -e "${GREEN}  ✅ Dependências OK${NC}"

echo -e "${YELLOW}[2/5] Criando estrutura...${NC}"
mkdir -p ~/sousa20/{frontend,assets,scripts,utils,data,logs}
echo -e "${GREEN}  ✅ Estrutura criada${NC}"

echo -e "${YELLOW}[3/5] Sincronizando com SOUSA_DRIVE...${NC}"
rclone sync SOUSA_DRIVE:SOUSA_ITINGA_V2 ~/sousa20 \
    --include "frontend/**" \
    --include "assets/**" \
    --include "scripts/**" \
    --include "utils/**" \
    --include "data/**" \
    --include "SOUSA_*" \
    --stats 30s
echo -e "${GREEN}  ✅ Sincronização concluída${NC}"

echo -e "${YELLOW}[4/5] Configurando aliases...${NC}"
sed -i '/alias sousa-/d' ~/.bashrc
cat >> ~/.bashrc << 'EOF'

# SOUSA 2.0 Aliases
alias sousa-status="cd ~/sousa20 && python3 scripts/consulta_ecossistema.py"
alias sousa-splash="cd ~/sousa20 && termux-open frontend/splash.html"
alias sousa-audit="cd ~/sousa20 && python3 -c \"import sys; sys.path.insert(0, '.'); from utils.security_auditor import SECURITY_AUDITOR; r=SECURITY_AUDITOR.gerar_relatorio_completo(); print(f'️ Veredicto: {r[\\\"veredicto_final\\\"]}')\""
EOF
source ~/.bashrc
echo -e "${GREEN}  ✅ Aliases configurados${NC}"

echo -e "${YELLOW}[5/5] Validação final...${NC}"
if [ -f "$HOME/sousa20/frontend/splash.html" ]; then
    echo -e "${GREEN}  ✅ Cena de Abertura instalada${NC}"
else
    echo -e "${RED}  ⚠️  Cena de Abertura não encontrada${NC}"
fi

echo ""
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   🟢 INSTALAÇÃO CONCLUÍDA${NC}"
echo -e "${GREEN}   🟢 ENGINE FURU PAWÄ!${NC}"
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "   Comandos:"
echo -e "     • sousa-status → Consulta ecossistema"
echo -e "     • sousa-splash → Testa animação"
echo -e "     • sousa-audit  → Auditoria de segurança"
echo ""
