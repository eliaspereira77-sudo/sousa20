param([switch]$Publicar)
$RepoDir = "C:\SOUSA_2.0_PRODUCAO"
$MirrorDir = "C:\SOUSA_2.0_ESPELHO"
# TRAVA_SSOT_REMOVIDA: # TRAVA_SSOT_REMOVIDA: $QuarantineDir = "C:\SOUSA_AUTO_HEAL_QUARANTINE"
$DriveFolderId = "1PjHMdIVHUr5CNKcl1qgi5l8TIMzQTtRr"

if (!(Test-Path "$RepoDir\.git")) { Write-Host "[ERRO] Repositorio nao encontrado." -ForegroundColor Red; return }
Push-Location $RepoDir
New-Item -ItemType Directory -Force -Path $MirrorDir, $QuarantineDir, "$RepoDir\logs" | Out-Null
$Branch = (git rev-parse --abbrev-ref HEAD).Trim()

if ($Publicar) {
    Write-Host "[SOUSA-REMOTE] Promocao Triplice (GitHub + Espelho + Drive)..." -ForegroundColor Cyan
    if (Test-Path "scripts\sousa_defensive_gate.py") {
        python scripts\sousa_defensive_gate.py
        if ($LASTEXITCODE -ne 0) { Write-Host "[BLOQUEIO GUARDIAN] Falha na auditoria." -ForegroundColor Red; Pop-Location; return }
    }
    git add -A
    if (git status --porcelain) {
        $Stamp = Get-Date -Format "yyyy-MM-dd HH:mm"
        git commit -m "sync(ssot): promocao triplice bancada [$Stamp]" --quiet
    }
    git push origin $Branch
    if ($LASTEXITCODE -ne 0) { Write-Host "[AVISO] Falha no push." -ForegroundColor Yellow; Pop-Location; return }

    robocopy $RepoDir $MirrorDir /MIR /XD .git logs models __pycache__ /XF *.vault *.conf youtube_canais_matriz.json /NFL /NDL /NJH /NJS /NC /NS /NP | Out-Null
    $BundlePath = "$MirrorDir\sousa20_ssot.bundle"
    git bundle create $BundlePath --all --quiet
    (Get-FileHash $BundlePath -Algorithm SHA256).Hash | Set-Content "$BundlePath.sha256"

    if (Test-Path "SOUSA_DRIVE_SYNC_AUTO.py") {
        Start-Job -Name "SousaDriveSync" -ScriptBlock { param($r, $f) Set-Location $r; python SOUSA_DRIVE_SYNC_AUTO.py --folder $f } -ArgumentList $RepoDir, $DriveFolderId | Out-Null
    }
    Write-Host "[TRIPLICE OK] GitHub atualizado, Espelho SHA-256 selado e Drive ativo!" -ForegroundColor Green
} else {
    Write-Host "[SOUSA-REMOTE] Sincronia Wolverine ativa na bancada..." -ForegroundColor Cyan
    if (!(Test-Connection -ComputerName github.com -Count 1 -Quiet)) {
        Write-Host "[OFFLINE] Modo local seguro." -ForegroundColor Yellow; Pop-Location; return
    }
    git fetch origin $Branch --quiet 2>$null
    $LocalHash = (git rev-parse HEAD).Trim()
    $RemoteHash = (git rev-parse "origin/$Branch").Trim()
    $RawZ = git status -z

    if (($LocalHash -ne $RemoteHash) -or ($RawZ)) {
        $Stamp = Get-Date -Format "yyyyMMdd_HHmmss"
        if ($RawZ) {
            $Files = ($RawZ -split "`0") | Where-Object { $_.Length -gt 3 } | ForEach-Object { $_.Substring(3).Trim('"') } | Where-Object { $_ -and (Test-Path -LiteralPath $_) }
            if ($Files) {
            }
        }
        git reset --hard "origin/$Branch" --quiet
        git clean -fd -e cofre_criptografado.vault -e rclone_vagoes_limpo.conf -e youtube_canais_matriz.json -e models/ -e logs/ --quiet
        Add-Content -Path "$RepoDir\logs\wolverine_sync.log" -Value "[$Stamp] AUTO-CURA executada ($LocalHash -> $RemoteHash)"
        Write-Host "[WOLVERINE OK] Bancada limpa e alinhada ao SSOT ($Branch)." -ForegroundColor Green
    } else {
        Write-Host "[OK] SOUSA IA e agentes 100% integros e sincronizados na bancada." -ForegroundColor Green
    }
}

if (Test-Path "SOUSA_JARVIS_MANIFESTO.json") {
    (Get-FileHash "SOUSA_JARVIS_MANIFESTO.json" -Algorithm SHA256).Hash | Set-Content "$RepoDir\logs\ssot_manifesto.sha256"
}
Pop-Location


