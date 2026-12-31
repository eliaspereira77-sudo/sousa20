<#
.SYNOPSIS
AGENTE SINCRONIZADOR — SOUSAILEON
Sincroniza SOUSA 2.0 com SOUSA_DRIVE no Google Drive
#>

$NomeAgente = "SOUSAILEON"
$Versao = "1.0 - ENGINE FURU PAWÄ"
$pastaLocal = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$nuvem = "SOUSA_DRIVE:SOUSA_2.0_PRODUCAO"

Write-Host "`n🦾 $NomeAgente — SISTEMA ATIVO" -ForegroundColor Cyan
Write-Host "⚙️  Versão: $Versao`n" -ForegroundColor Gray

Write-Host "🔍 Verificando conexão com SOUSA_DRIVE..." -ForegroundColor Yellow
rclone lsd SOUSA_DRIVE: --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "`n⚠️ Conexão falhou! Reconectando..." -ForegroundColor Red
    rclone config reconnect SOUSA_DRIVE:
}

Write-Host "`n🚀 SOUSAILEON em ação — sincronizando..." -ForegroundColor Green
Write-Host "📂 Local: $pastaLocal"
Write-Host "☁️  Nuvem: $nuvem`n"

rclone sync $pastaLocal $nuvem -P `
  --progress `
  --exclude ".git/**" `
  --exclude "node_modules/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --exclude "OneDrive/**" `
  --log-file "SOUSAILEON_Sincronizacao.log"

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ $NomeAgente — TAREFA CONCLUÍDA!" -ForegroundColor Green
} else {
    Write-Host "`n⚠️ Código de retorno: $LASTEXITCODE" -ForegroundColor Red
    Write-Host "📋 Consulte o log: SOUSAILEON_Sincronizacao.log`n" -ForegroundColor Gray
}
