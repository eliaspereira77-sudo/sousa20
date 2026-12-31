# VIGIA_AUTORIZADO_PRODUTOR.ps1 - Lei SSOT | Regra 0800 | Agente PRODUTOR
$Downloads = [Environment]::GetFolderPath("UserProfile") + "\Downloads"
$BaseProd  = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$ScriptIng = "$BaseProd\SCRIPTS\INGESTAO_PRODUTOR_PC.ps1"
$ScriptRen = "$BaseProd\SCRIPTS\OPENMONTAGE_RENDER_PRODUTOR.py"

$Watcher = New-Object System.IO.FileSystemWatcher
$Watcher.Path = $Downloads
$Watcher.IncludeSubdirectories = $false
$Watcher.EnableRaisingEvents = $true

$Acao = {
    $Caminho = $Event.SourceEventArgs.FullPath
    $Ext = [System.IO.Path]::GetExtension($Caminho).ToLower()
    if ($Ext -in @(".mp4", ".png", ".jpg", ".jpeg", ".webp", ".wav", ".mp3")) {
        Start-Sleep -Seconds 2
        Write-Host "`n[SOUSA 2.0] Autorizacao confirmada via download: $(Split-Path $Caminho -Leaf)" -ForegroundColor Cyan
        powershell -ExecutionPolicy Bypass -File $ScriptIng
        if (Get-Command python -ErrorAction SilentlyContinue) {
            python $ScriptRen
        }
    }
}

Register-ObjectEvent $Watcher "Created" -Action $Acao | Out-Null
Register-ObjectEvent $Watcher "Renamed" -Action $Acao | Out-Null

Write-Host "[SOUSA 2.0 - VIGIA ATIVO] Aguardando arquivos autorizados em Downloads..." -ForegroundColor Green
Write-Host "Mantenha esta janela minimizada. Pressione Ctrl+C para encerrar." -ForegroundColor Yellow

while ($true) { Start-Sleep -Seconds 5 }
