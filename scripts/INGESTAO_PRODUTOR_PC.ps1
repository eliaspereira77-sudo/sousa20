# INGESTAO_PRODUTOR_PC.ps1 - Lei SSOT | Regra 0800 | Agente PRODUTOR
$ErrorActionPreference = "Stop"
$Downloads = [Environment]::GetFolderPath("UserProfile") + "\Downloads"
$BaseProd  = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$PastaRaw  = "$BaseProd\MIDIA_ENTRADA\PRODUTOR_RAW"
$Recibo    = "$PastaRaw\RECIBO_MIDIA_SHA256.txt"

New-Item -ItemType Directory -Force -Path $PastaRaw | Out-Null

$Extensoes = @("*.mp4", "*.png", "*.jpg", "*.jpeg", "*.webp", "*.wav", "*.mp3")
$Arquivos  = Get-ChildItem -Path $Downloads -File | Where-Object { $Extensoes -contains "*$($_.Extension.ToLower())" }

if ($Arquivos.Count -eq 0) {
    Write-Host "[SOUSA 2.0] Nenhuma midia nova encontrada em Downloads." -ForegroundColor Yellow
    exit
}

$DataCarimbo = Get-Date -Format "yyyyMMdd_HHmmss"
Add-Content -Path $Recibo -Value "`n=== LOTE DE INGESTAO: $DataCarimbo ==="

foreach ($Arq in $Arquivos) {
    $Tipo = switch ($Arq.Extension.ToLower()) {
        ".mp4"  { "CENA" }
        ".wav"  { "VOZ_MESTRE" }
        ".mp3"  { "TRILHA" }
        default { "FRAME" }
    }
    $NomeLimpo = ($Arq.BaseName -replace '[^a-zA-Z0-9_-]', '_').ToUpper()
    $NovoNome  = "${Tipo}_${DataCarimbo}_${NomeLimpo}$($Arq.Extension.ToLower())"
    $Destino   = Join-Path $PastaRaw $NovoNome

    Move-Item -Path $Arq.FullName -Destination $Destino -Force
    $Hash = (Get-FileHash -Path $Destino -Algorithm SHA256).Hash
    Add-Content -Path $Recibo -Value "$NovoNome | SHA256: $Hash"
    Write-Host "[OK] $NovoNome -> Carimbado e movido." -ForegroundColor Green
}

if (Get-Command rclone -ErrorAction SilentlyContinue) {
    Write-Host "[SOUSA 2.0] Sincronizando com Google Drive (MIDIA_QUENTE)..." -ForegroundColor Cyan
    rclone copy "$PastaRaw" "SOUSA_DRIVE:SOUSA_2.0_POOL/MIDIA_QUENTE" --progress
} else {
    Write-Host "[AVISO] rclone nao encontrado no PATH. Arquivos prontos localmente em $PastaRaw." -ForegroundColor Yellow
}

Write-Host "[CONCLUIDO] Prova dos Noves + Prova Exata registrada em $Recibo" -ForegroundColor Green
