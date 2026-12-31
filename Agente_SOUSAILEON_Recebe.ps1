<#
.SYNOPSIS
AGENTE RECEPCIONISTA — SOUSAILEON INVERSO
Sincroniza DA NUVEM SOUSA_DRIVE → PASTA LOCAL SOUSA 2.0
#>

$NomeAgente = "SOUSAILEON-INVERSO"
$Versao = "1.0-INVERSO - ENGINE FURU PAWÄ"
$origemNuvem = "SOUSA_DRIVE:SOUSA_2.0_PRODUCAO"
$pastaDestinoLocal = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"

Write-Host "`n🦾 $NomeAgente — BAIXANDO DA NUVEM" -ForegroundColor Cyan
Write-Host "⚙️  Versão: $Versao`n" -ForegroundColor Gray

Write-Host "🔍 Verificando conexão com SOUSA_DRIVE..." -ForegroundColor Yellow
rclone lsd SOUSA_DRIVE: --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "`n⚠️ Conexão falhou! Reconectando..." -ForegroundColor Red
    rclone config reconnect SOUSA_DRIVE:
}

Write-Host "`n🚀 SOUSAILEON recebendo arquivos..." -ForegroundColor Green
Write-Host "☁️  Origem: $origemNuvem"
Write-Host "📂 Destino: $pastaDestinoLocal`n"

rclone sync $origemNuvem $pastaDestinoLocal -P `
  --progress `
  --exclude ".git/**" `
  --exclude "node_modules/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --exclude "OneDrive/**" `
  --log-file "SOUSAILEON_Recebendo.log"

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ $NomeAgente — ARQUIVOS ATUALIZADOS!" -ForegroundColor Green
} else {
    Write-Host "`n⚠️ Código de retorno: $LASTEXITCODE" -ForegroundColor Red
    Write-Host "📋 Consulte o log: SOUSAILEON_Recebendo.log`n" -ForegroundColor Gray
}
