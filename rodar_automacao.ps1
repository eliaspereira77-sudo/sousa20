# ==========================================
# SOUSA 2.0 - WRAPPER DE EXECUÇÃO POWERSHELL
# ==========================================

# 1. Configuração das Variáveis de Ambiente Soberanas
$env:FACEBOOK_PAGE_ACCESS_TOKEN="seu_token_de_pagina_aqui"
$env:FACEBOOK_PAGE_ID="seu_page_id_aqui"
$env:INSTAGRAM_BUSINESS_ACCOUNT_ID="seu_instagram_id_aqui"
$env:TELEGRAM_BOT_TOKEN="seu_token_do_bot_telegram_aqui"
$env:TELEGRAM_CHAT_ID="seu_chat_id_aqui"

# 2. Navegação para o diretório de trabalho do projeto
Set-Location -Path "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"

# 3. Execução do Script Supremo com registro de log
$dataAtual = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Add-Content -Path "log_automacao.log" -Value "--------------------------------------------------"
Add-Content -Path "log_automacao.log" -Value "Início da execução (PowerShell): $dataAtual"

python fluxo_supremo_sousa20_telegram.py *>&1 | Out-File -Append -FilePath "log_automacao.log"

$dataFim = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Add-Content -Path "log_automacao.log" -Value "Fim da execução (PowerShell): $dataFim"

Write-Host "[SOUSA 2.0] Execução via PowerShell concluída com sucesso!" -ForegroundColor Green
