<#
.SYNOPSIS
ISOLAR SOUSA 2.0 — Mantém só o que pertence ao sistema
Exclui da sincronização tudo que não faz parte
#>

$Nome = "ISOLAR_SOUSA_2.0"
$PastaRaiz = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Write-Host "`n🔒 $Nome — ISOLANDO ARQUIVOS" -ForegroundColor Cyan
Write-Host "📂 Raiz: $PastaRaiz"
Write-Host "☁️  Nuvem: $Nuvem`n"

Write-Host "✅ Incluindo APENAS o que pertence ao SOUSA 2.0..." -ForegroundColor Green
Write-Host "⚠️  Excluindo tudo o que não faz parte...`n" -ForegroundColor Yellow

rclone sync $PastaRaiz $Nuvem `
  --progress `
  --include "SOUSA_2.0/**" `
  --include "marketingskills/**" `
  --include "skills/**" `
  --include "*.ps1" `
  --include "*.md" `
  --include "*.json" `
  --include "*.txt" `
  --include "*.py" `
  --include "*.sh" `
  --include "*.js" `
  --include "*.html" `
  --include "*.css" `
  --include "*.env" `
  --include ".agents/**" `
  --exclude "**" `
  --exclude "OneDrive/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --exclude "node_modules/**" `
  --exclude ".git/**" `
  --exclude "*.bak" `
  --exclude "~**" `
  --resilient

if ($LASTEXITCODE -eq 0) {
  Write-Host "`n✅ ISOLAMENTO CONCLUÍDO!" -ForegroundColor Green
  Write-Host "📤 Apenas arquivos do SOUSA 2.0 enviados para SOUSA_COMPUTER"
  Write-Host "🚫 Arquivos de fora foram mantidos fora`n"
} else {
  Write-Host "`n⚠️ Código: $LASTEXITCODE" -ForegroundColor Red
}
