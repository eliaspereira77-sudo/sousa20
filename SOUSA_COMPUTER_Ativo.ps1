<#
.SYNOPSIS
SOUSA COMPUTER — Sincronização Bidirecional
Conecta PC ↔ Nuvem — o que já existe, mantém vivo
#>

$Nome = "SOUSA_COMPUTER"
$Local = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Write-Host "`n🔄 $Nome — CONECTANDO PC ↔ NUVEM" -ForegroundColor Cyan
Write-Host "📂 Local: $Local"
Write-Host "☁️  Nuvem: $Nuvem`n"

rclone bisync $Local $Nuvem `
  --progress `
  --conflict-resolve newer `
  --exclude ".git/**" `
  --exclude "node_modules/**" `
  --exclude "OneDrive/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --resilient

if ($LASTEXITCODE -eq 0) {
  Write-Host "`n✅ $Nome — ATIVO E SINCRONIZADO!" -ForegroundColor Green
  Write-Host "☁️  Pode desligar o PC — SOUSA COMPUTER fica vivo na nuvem!`n" -ForegroundColor Cyan
} else {
  Write-Host "`n⚠️ Código de retorno: $LASTEXITCODE" -ForegroundColor Red
}
