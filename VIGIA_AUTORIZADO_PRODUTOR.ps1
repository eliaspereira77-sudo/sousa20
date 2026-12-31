# VIGIA_AUTORIZADO_PRODUTOR.ps1 | Trava Credencial Google Local (<= 350 linhas)
$ErrorActionPreference = "Stop"
$PastaProd = $PSScriptRoot
if (-not $PastaProd) { $PastaProd = $PWD.Path }

function Test-CredencialGoogleLocal {
    $Cfg = (rclone config file | Select-Object -Last 1).Trim()
    if (-not (Test-Path $Cfg)) {
        throw "BLOQUEADO [SOUSA_GUARDIAN]: Credencial rclone ausente neste PC."
    }
    $Remoto = (rclone listremotes | Select-Object -First 1).Trim()
    if (-not $Remoto) {
        throw "BLOQUEADO [SOUSA_GUARDIAN]: Nenhuma conta Google vinculada neste PC."
    }
    $null = rclone about $Remoto 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "BLOQUEADO [SOUSA_GUARDIAN]: Sessao Google expirada ou desconectada. Vigia encerrado."
    }
    return $Remoto
}

# Validacao obrigatoria antes de ligar o monitoramento
$RemotoAtivo = Test-CredencialGoogleLocal
$PastaDownloads = "$env:USERPROFILE\Downloads"
$ScriptIngestao = Join-Path $PastaProd "INGESTAO_PRODUTOR_PC.ps1"

$Watcher = New-Object System.IO.FileSystemWatcher
$Watcher.Path = $PastaDownloads
$Watcher.Filter = "*.*"
$Watcher.IncludeSubdirectories = $false
$Watcher.EnableRaisingEvents = $true

Write-Host "[SOUSA_GUARDIAN OK] Vigia ativo exclusivamente sob credencial Google ($RemotoAtivo) em $env:COMPUTERNAME." -ForegroundColor Green
Write-Host "Monitorando: $PastaDownloads | Pressione Ctrl+C para encerrar." -ForegroundColor Cyan

try {
    while ($true) {
        $Evento = $Watcher.WaitForChanged([System.IO.WatcherChangeTypes]::Created -bor [System.IO.WatcherChangeTypes]::Renamed, 3000)
        if (-not $Evento.TimedOut) {
            $Nome = $Evento.Name
            if ($Nome -match '^(Gemini_Generated_Image_|FRAME_|CENA_|VOZ_MESTRE_|TRILHA_)' -and $Nome -notmatch '\.(crdownload|tmp|part)$') {
                Start-Sleep -Seconds 2
                # Revalida a credencial Google no exato instante antes de agir
                $null = Test-CredencialGoogleLocal
                if (Test-Path $ScriptIngestao) {
                    & $ScriptIngestao
                }
            }
        }
    }
} finally {
    $Watcher.EnableRaisingEvents = $false
    $Watcher.Dispose()
    Write-Host "Vigia encerrado com seguranca." -ForegroundColor Yellow
}
