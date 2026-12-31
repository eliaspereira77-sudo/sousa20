<#
.SYNOPSIS
CLONE VIVO — Envia para a nuvem
PC pode desligar depois de concluído
#>

$Nome = "CLONE_SOUSA_VIVO"
$Local = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$Nuvem = "SOUSA_DRIVE:CLONE_DIGITAL_SOUSA_2.0"

Write-Host "`n☁️  $Nome — ENVIANDO PARA NUVEM" -ForegroundColor Cyan
Write-Host "📂 $Local"
Write-Host "☁️  $Nuvem`n"

rclone bisync $Local $Nuvem `
  --resync `
  --progress `
  --conflict-resolve newer `
  --exclude ".git/**" `
  --exclude "node_modules/**" `
  --exclude "OneDrive/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --resilient

if ($LASTEXITCODE -eq 0) {
  Write-Host "`n✅ CLONE ATUALIZADO — Pode desligar o PC!" -ForegroundColor Green
} else {
  Write-Host "`n⚠️ Código: $LASTEXITCODE" -ForegroundColor Red
}
