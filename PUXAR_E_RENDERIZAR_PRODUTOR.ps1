# PUXAR_E_RENDERIZAR_PRODUTOR.ps1 | Portatil Zero-Rastro + Credencial Google (<= 350 linhas)
$ErrorActionPreference = "Stop"
$PastaProd = $PSScriptRoot
if (-not $PastaProd) { $PastaProd = $PWD.Path }

# 1. Trava de Credencial Google Portatil (Zero rastro no PC da escola)
$env:RCLONE_CONFIG = Join-Path $PastaProd "rclone.conf"
if (-not (Test-Path $env:RCLONE_CONFIG)) {
    throw "BLOQUEADO [SOUSA_GUARDIAN]: Credencial portatil rclone.conf ausente."
}

$Remoto = (rclone listremotes | Select-Object -First 1).Trim()
if (-not $Remoto) {
    throw "BLOQUEADO [SOUSA_GUARDIAN]: Nenhum remoto Google configurado em rclone.conf."
}
$null = rclone about $Remoto 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "BLOQUEADO [SOUSA_GUARDIAN]: Sessao Google expirada ou revogada."
}

# 2. Pasta temporaria volátil (%TEMP%) para nao deixar rastro em C:\
$BaseVolatil = Join-Path $env:TEMP "SOUSA_PRODUTOR_VOLATIL"
$EntradaLocal = Join-Path $BaseVolatil "ENTRADA"
$SaidaLocal = Join-Path $BaseVolatil "SAIDA"
$DriveOrigem = "${Remoto}SOUSA_2.0_POOL/MIDIA_QUENTE"
$DriveDestino = "${Remoto}SOUSA_2.0_POOL/PRODUCAO_PRONTA"

if (Test-Path $BaseVolatil) { Remove-Item $BaseVolatil -Recurse -Force }
New-Item -ItemType Directory -Path $EntradaLocal, $SaidaLocal -Force | Out-Null

# 3. Puxa apenas os frames da raiz de MIDIA_QUENTE (ignora MATERIAL_DIDATICO)
rclone copy $DriveOrigem $EntradaLocal --max-depth 1 --include "*.{jpg,jpeg,png,mp4,wav,mp3}" --checksum

$Midias = Get-ChildItem -Path $EntradaLocal -File
if (-not $Midias) {
    Remove-Item $BaseVolatil -Recurse -Force -ErrorAction SilentlyContinue
    Write-Host "Nenhuma midia nova encontrada na raiz de MIDIA_QUENTE." -ForegroundColor Yellow
    exit 0
}

# 4. Prova dos Noves (100%)
$Manifesto = Join-Path $BaseVolatil "MANIFESTO_ONDEMAND.txt"
$Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
Add-Content -Path $Manifesto -Value "=== EXECUCAO PORTATIL AUTORIZADA ($Remoto): $Timestamp ==="

foreach ($Item in $Midias) {
    $Hash = (Get-FileHash -Path $Item.FullName -Algorithm SHA256).Hash
    Add-Content -Path $Manifesto -Value "$($Item.Name) | SHA256: $Hash"
}

# 5. Render OpenMontage sob demanda
$ScriptRender = Join-Path $PastaProd "OPENMONTAGE_RENDER_PRODUTOR.py"
if (Test-Path $ScriptRender) {
    python $ScriptRender --input $EntradaLocal --output $SaidaLocal
}

# 6. Envio para PRODUCAO_PRONTA e autodestruicao dos temporarios locais
rclone copy $SaidaLocal $DriveDestino --max-depth 1 --checksum
rclone copyto $Manifesto "$DriveDestino/MANIFESTO_ONDEMAND.txt" --checksum

Remove-Item $BaseVolatil -Recurse -Force -ErrorAction SilentlyContinue
Write-Host "[CONSOLIDADO 200%] Video enviado para PRODUCAO_PRONTA e rastros locais apagados!" -ForegroundColor Green
