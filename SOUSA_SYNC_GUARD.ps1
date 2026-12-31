# SOUSA_SYNC_GUARD.ps1 - Orquestrador SSOT (MAX_LINES <= 350)
. "$PSScriptRoot\SOUSA_SYNC_GUARD_CORE.ps1"
function Consolidate-Observation {
    param($Manifest, $Inventory, $Diff, $Classified)

    $record = [PSCustomObject]@{
        version              = $Version
        mode                 = $Mode
        executedAt           = (Get-Date).ToUniversalTime().ToString("o")
        manifestAuthority    = $Manifest.authority
        manifestVersion      = $Manifest.version
        inventoryTimestamp   = $Inventory.timestamp
        root                 = $Inventory.root
        diffSummary          = [PSCustomObject]@{
            expected         = $Diff.expectedCount
            found            = $Diff.foundCount
            divergenceCount  = @($Diff.divergences).Count
        }
        classificationTotals = $Classified.totals
        isolateBreakdown     = @{}
        notes                = @(
            "ObservaÃ§Ã£o concluÃ­da. Nenhuma mutaÃ§Ã£o realizada.",
            "Runtime nÃ£o promoveu nenhum estado divergente a Source of Truth."
        )
    }

    foreach ($sub in $Classified.byIsolateSubtype.Keys) {
        $record.isolateBreakdown[$sub] = @($Classified.byIsolateSubtype[$sub]).Count
    }

    $historyDir = Join-Path $Pasta "_SOUSA_SYNC_HISTORY"
    if (-not (Test-Path $historyDir)) {
        New-Item -ItemType Directory -Path $historyDir -Force | Out-Null
    }

    $stamp = (Get-Date).ToString("yyyyMMdd_HHmmss")
    $historyFile = Join-Path $historyDir "observation_$stamp.json"
    $lastFile    = Join-Path $historyDir "LAST_OBSERVATION.json"

    try {
        $record | ConvertTo-Json -Depth 10 | Set-Content -Path $historyFile -Encoding UTF8
        $record | ConvertTo-Json -Depth 10 | Set-Content -Path $lastFile -Encoding UTF8
    }
    catch {
        Write-Wolverine "Consolidate-Observation" $_
        $record.notes += "Falha ao persistir consolidaÃ§Ã£o: $($_.Exception.Message)"
    }

    return $record
}

# 6. RELATÃ“RIO SOBERANO AO FUNDADOR

function Build-SovereignReport {
    param($Manifest, $Inventory, $Diff, $Classified, $Consolidation)

    $report = [PSCustomObject]@{
        title            = "SOUSA_SYNC_GUARD â€” RelatÃ³rio de ObservaÃ§Ã£o"
        version          = $Version
        mode             = $Mode
        generatedAt      = (Get-Date).ToUniversalTime().ToString("o")
        authority        = $Manifest.authority
        root             = $Inventory.root
        executiveSummary = [PSCustomObject]@{
            totalDivergences          = $Classified.rawCount
            byCategory                = $Classified.totals
            isolateBreakdown          = $Consolidation.isolateBreakdown
            actionRequiredFromFounder = @()
        }
        details = [PSCustomObject]@{
            missingCritical           = @()
            hashMismatches            = @()
            itemsRequiringSovereignty = @()
        }
        notes = @(
            "Este relatÃ³rio foi gerado em modo OBSERVAÃ‡ÃƒO.",
            "Nenhuma alteraÃ§Ã£o foi feita no ambiente de produÃ§Ã£o.",
            "O runtime respeitou a regra: estado divergente NÃƒO foi promovido a Source of Truth."
        )
    }

    foreach ($item in @($Classified.byCategory.ISOLAR)) {
        if ($item.subtype -eq $ISOLATE_SUBTYPES.DIVERGENCIA_REAL_SOBERANIA -or $item.confidence -eq "LOW") {
            $report.details.itemsRequiringSovereignty += $item
            $report.executiveSummary.actionRequiredFromFounder += [PSCustomObject]@{
                path      = $item.divergence.path
                reason    = $item.reason
                suggested = "Avaliar e autorizar destino (isolar definitivamente / integrar / descartar)"
            }
        }
    }

    foreach ($item in @($Classified.byCategory.REPARAR)) {
        $report.details.missingCritical += $item
    }

    foreach ($item in @($Classified.byCategory.APRIMORAR)) {
        if ($item.divergence.type -eq "HASH_MISMATCH") {
            $report.details.hashMismatches += $item
        }
    }

    return $report
}

# WOLVERINE

function Write-Wolverine {
    param([string]$Context, $ErrorRecord)
    $entry = [PSCustomObject]@{
        timestamp = (Get-Date).ToUniversalTime().ToString("o")
        context   = $Context
        message   = $ErrorRecord.Exception.Message
    }
    Write-Host "[WOLVERINE][$Context] $($entry.message)" -ForegroundColor DarkYellow
}

# PONTO DE ENTRADA â€” CAMINHO FELIZ DE OBSERVAÃ‡ÃƒO

function Invoke-ObservationCycle {
    Write-Host ""
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host " SOUSA_SYNC_GUARD â€” Ciclo de ObservaÃ§Ã£o" -ForegroundColor Cyan
    Write-Host " VersÃ£o: $Version | Modo: $Mode" -ForegroundColor Cyan
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host "Pasta alvo: $Pasta" -ForegroundColor Gray
    Write-Host ""

    $result = [PSCustomObject]@{
        success       = $false
        version       = $Version
        mode          = $Mode
        report        = $null
        consolidation = $null
        error         = $null
    }

    try {
        # 1. Source of Truth
        Write-Host "[1/6] Lendo manifesto canÃ´nico..." -ForegroundColor Yellow
        $manifest = Get-CanonicalManifest

        # 2. InventÃ¡rio
        Write-Host "[2/6] Inventariando estado real..." -ForegroundColor Yellow
        $inventory = Get-RuntimeInventory

        # 3. Diff
        Write-Host "[3/6] Calculando diff..." -ForegroundColor Yellow
        $diff = Compute-Diff -Manifest $manifest -Inventory $inventory

        # 4. ClassificaÃ§Ã£o
        Write-Host "[4/6] Classificando divergÃªncias..." -ForegroundColor Yellow
        $classified = Classify-Divergences -Diff $diff

        # 5. ConsolidaÃ§Ã£o
        Write-Host "[5/6] Consolidando (somente registro)..." -ForegroundColor Yellow
        $consolidation = Consolidate-Observation -Manifest $manifest -Inventory $inventory -Diff $diff -Classified $classified

        # 6. RelatÃ³rio
        Write-Host "[6/6] Gerando relatÃ³rio soberano..." -ForegroundColor Yellow
        $report = Build-SovereignReport -Manifest $manifest -Inventory $inventory -Diff $diff -Classified $classified -Consolidation $consolidation

        $result.success       = $true
        $result.report        = $report
        $result.consolidation = $consolidation

        # Exibir resumo
        Write-Host ""
        Write-Host "========== RESUMO EXECUTIVO ==========" -ForegroundColor Green
        Write-Host "Total de divergÃªncias : $($report.executiveSummary.totalDivergences)" -ForegroundColor White
        Write-Host "REUTILIZAR            : $($report.executiveSummary.byCategory.REUTILIZAR)" -ForegroundColor White
        Write-Host "APRIMORAR             : $($report.executiveSummary.byCategory.APRIMORAR)" -ForegroundColor White
        Write-Host "INTEGRAR              : $($report.executiveSummary.byCategory.INTEGRAR)" -ForegroundColor White
        Write-Host "REPARAR               : $($report.executiveSummary.byCategory.REPARAR)" -ForegroundColor White
        Write-Host "ISOLAR                : $($report.executiveSummary.byCategory.ISOLAR)" -ForegroundColor White
        Write-Host ""
        Write-Host "Itens que exigem soberania do Fundador: $($report.executiveSummary.actionRequiredFromFounder.Count)" -ForegroundColor Cyan
        Write-Host "HistÃ³rico gravado em: $Pasta\_SOUSA_SYNC_HISTORY" -ForegroundColor Gray
        Write-Host "======================================" -ForegroundColor Green
    }
    catch {
        Write-Wolverine "Invoke-ObservationCycle" $_
        $result.error = $_.Exception.Message
        Write-Host "ERRO no ciclo: $($_.Exception.Message)" -ForegroundColor Red
    }

    return $result
}

# EXECUÃ‡ÃƒO

$resultado = Invoke-ObservationCycle

# Salva o relatÃ³rio completo tambÃ©m
$reportFile = Join-Path $Pasta "_SOUSA_SYNC_HISTORY\LAST_REPORT.json"
if ($resultado.report) {
    $resultado.report | ConvertTo-Json -Depth 10 | Set-Content -Path $reportFile -Encoding UTF8
    Write-Host ""
    Write-Host "RelatÃ³rio completo salvo em:" -ForegroundColor Cyan
    Write-Host "  $reportFile" -ForegroundColor White
}

Write-Host ""
Write-Host "Pressione qualquer tecla para sair..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
