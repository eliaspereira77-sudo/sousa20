#!/bin/bash
CYAN='\033[0;36m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; RED='\033[0;31m'; NC='\033[0m'
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo -e "${CYAN}  🦁 INSTALADOR OFICIAL SOUSA 2.0${NC}"
echo -e "${CYAN}  ️  Holding Familiar Sousa — Elias Pereira de Sousa${NC}"
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo ""

if [ ! -d "/data/data/com.termux" ]; then echo -e "${RED}  ❌ ERRO: Exclusivo para Termux (Android)${NC}"; exit 1; fi

echo -e "${YELLOW}[1/4] Verificando dependências...${NC}"
command -v python3 >/dev/null || pkg install python -y
command -v rclone >/dev/null || pkg install rclone -y
echo -e "${GREEN}  ✅ Dependências OK${NC}"

echo -e "${YELLOW}[2/4] Criando estrutura...${NC}"
mkdir -p ~/sousa20/{frontend,assets/fundador,scripts,utils,data,logs,docs}
echo -e "${GREEN}  ✅ Estrutura criada${NC}"

echo -e "${YELLOW}[3/4] Sincronizando com SOUSA_DRIVE (Blindado)...${NC}"
rclone sync SOUSA_DRIVE:SOUSA_ITINGA_V2 ~/sousa20 --filter-from ~/sousa20/scripts/rclone_filtro_sousa20.txt --stats 30s
echo -e "${GREEN}  ✅ Sincronização concluída${NC}"

echo -e "${YELLOW}[4/4] Configurando aliases...${NC}"
sed -i '/alias sousa-/d' ~/.bashrc
cat >> ~/.bashrc << 'EOF'
alias sousa-status="cd ~/sousa20 && python3 scripts/consulta_ecossistema.py"
alias sousa-splash="cd ~/sousa20 && termux-open frontend/splash.html"
alias sousa-audit="cd ~/sousa20 && python3 -c \"import sys; sys.path.insert(0, '.'); from utils.security_auditor import SECURITY_AUDITOR; r=SECURITY_AUDITOR.gerar_relatorio_completo(); print(f'🛡️ Veredicto: {r[\\\"veredicto_final\\\"]}')\""
EOF
source ~/.bashrc
echo -e "${GREEN}  ✅ Aliases configurados${NC}"

echo ""
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   🟢 INSTALAÇÃO CONCLUÍDA${NC}"
echo -e "${GREEN}   🟢 ENGINE FURU PAWÄ!${NC}"
echo -e "${CYAN}═══════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "   Comandos: sousa-status | sousa-splash | sousa-audit"
