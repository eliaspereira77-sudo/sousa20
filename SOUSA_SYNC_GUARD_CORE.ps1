# SOUSA_SYNC_GUARD_CORE.ps1 - Lei SSOT (MAX_LINES <= 350)
# SOUSA_SYNC_GUARD.ps1
# -------------------------------------------------------------------------------------------------
# ExtensÃ£o de SOUSA_AUTOGESTAO_ELO (versÃ£o PowerShell nativa)
# Caminho feliz mÃ­nimo de sincronizaÃ§Ã£o â€” MODO OBSERVAÃ‡ÃƒO (v0.1.0)
#
# PrincÃ­pios permanentes aplicados:
# - AutomaÃ§Ã£o 99,99% / Soberania 0,01%
# - Source of Truth Ãºnico e autoritativo (manifesto canÃ´nico)
# - Runtime NUNCA promove estado divergente a novo Source of Truth
# - Reutilizar > Aprimorar > Integrar > Reparar > Isolar
# - Nenhuma mutaÃ§Ã£o de produÃ§Ã£o nesta versÃ£o
# - Wolverine como comportamento transversal
# - SOUSA cuida do prÃ³prio SOUSA
#
# Fluxo obrigatÃ³rio desta versÃ£o:
#   1. Ler manifesto canÃ´nico (Source of Truth)
#   2. Inventariar estado real da pasta
#   3. Diff (esperado Ã— encontrado)
#   4. Classificar divergÃªncias
#   5. Consolidar (registro + memÃ³ria)
#   6. RelatÃ³rio soberano ao Fundador
#
# Proibido nesta versÃ£o:
#   - Qualquer exclusÃ£o ou alteraÃ§Ã£o de arquivos de produÃ§Ã£o
#   - Qualquer promoÃ§Ã£o automÃ¡tica de estado local a SoT
#
# Uso:
#   .\SOUSA_SYNC_GUARD.ps1
#   ou
#   .\SOUSA_SYNC_GUARD.ps1 -Pasta "C:\caminho\para\SOUSA_2.0_PRODUCAO"

param(
    [string]$Pasta = $PSScriptRoot
)

$ErrorActionPreference = "Stop"
$Version = "0.1.0-observation"
$Mode    = "OBSERVATION"

# CONSTANTES E CATEGORIAS

$CATEGORIES = @{
    REUTILIZAR = "REUTILIZAR"
    APRIMORAR  = "APRIMORAR"
    INTEGRAR   = "INTEGRAR"
    REPARAR    = "REPARAR"
    ISOLAR     = "ISOLAR"
}

$ISOLATE_SUBTYPES = @{
    HISTORICO                  = "HISTORICO"
    DUPLICATA                  = "DUPLICATA"
    ORFAO                      = "ORFAO"
    BACKUP                     = "BACKUP"
    QUARENTENA                 = "QUARENTENA"
    ARTEFATO_DEV               = "ARTEFATO_DEV"
    MEMORIA                    = "MEMORIA"
    DIVERGENCIA_REAL_SOBERANIA = "DIVERGENCIA_REAL_SOBERANIA"
}

# 1. SOURCE OF TRUTH â€” Manifesto CanÃ´nico

function Get-CanonicalManifest {
    $manifestPath = Join-Path $Pasta "SOUSA_SOT_MANIFEST.json"

    if (Test-Path $manifestPath) {
        try {
            $raw = Get-Content -Path $manifestPath -Raw -Encoding UTF8
            return $raw | ConvertFrom-Json
        }
        catch {
            Write-Wolverine "Get-CanonicalManifest" $_
        }
    }

    # Manifesto placeholder de observaÃ§Ã£o (nÃ£o Ã© Source of Truth real)
    return [PSCustomObject]@{
        version         = "0.0.0-observation"
        generatedAt     = (Get-Date).ToUniversalTime().ToString("o")
        authority       = "OBSERVATION_PLACEHOLDER"
        modules         = @()
        ignoredPatterns = @("*.bak", "*backup*", "*quarentena*", "*old*", "*tmp*", "*test*")
        notes           = "Manifesto placeholder. Substituir pelo manifesto gerado pelo pipeline (Git)."
    }
}

# 2. INVENTÃRIO â€” Estado real da pasta

function Get-RuntimeInventory {
    $inventory = [PSCustomObject]@{
        timestamp   = (Get-Date).ToUniversalTime().ToString("o")
        environment = "WINDOWS_LOCAL"
        root        = $Pasta
        files       = @()
        notes       = @()
    }

    try {
        $files = Get-ChildItem -Path $Pasta -File -Recurse -ErrorAction SilentlyContinue |
                 Where-Object { $_.Extension -match '\.(js|gs|json|ps1|md|txt)$' }

        foreach ($f in $files) {
            $rel = $f.FullName.Substring($Pasta.Length).TrimStart('\','/')
            $hash = $null
            try {
                $hash = (Get-FileHash -Path $f.FullName -Algorithm SHA256).Hash
            } catch {}

            $inventory.files += [PSCustomObject]@{
                path     = $rel
                fullPath = $f.FullName
                size     = $f.Length
                hash     = $hash
                lastWrite = $f.LastWriteTimeUtc.ToString("o")
            }
        }

        $inventory.notes += "InventÃ¡rio concluÃ­do. Total de arquivos relevantes: $($inventory.files.Count)"
    }
    catch {
        Write-Wolverine "Get-RuntimeInventory" $_
        $inventory.notes += "Falha parcial no inventÃ¡rio: $($_.Exception.Message)"
    }

    return $inventory
}

# 3. DIFF â€” Esperado Ã— Encontrado

function Compute-Diff {
    param($Manifest, $Inventory)

    $diff = [PSCustomObject]@{
        timestamp       = (Get-Date).ToUniversalTime().ToString("o")
        expectedCount   = @($Manifest.modules).Count
        foundCount      = @($Inventory.files).Count
        divergences     = @()
        summary         = [PSCustomObject]@{
            missingInRuntime     = @()
            unexpectedInRuntime  = @()
            hashMismatch         = @()
        }
    }

    $expectedMap = @{}
    foreach ($m in @($Manifest.modules)) {
        $key = if ($m.path) { $m.path } else { $m.id }
        $expectedMap[$key] = $m
    }

    foreach ($f in @($Inventory.files)) {
        $key = $f.path
        if (-not $expectedMap.ContainsKey($key)) {
            $diff.summary.unexpectedInRuntime += $f
            $diff.divergences += [PSCustomObject]@{
                type     = "UNEXPECTED"
                path     = $key
                found    = $f
                expected = $null
            }
        }
        else {
            $exp = $expectedMap[$key]
            if ($exp.hash -and $f.hash -and ($exp.hash -ne $f.hash)) {
                $diff.summary.hashMismatch += [PSCustomObject]@{
                    path     = $key
                    expected = $exp.hash
                    found    = $f.hash
                }
                $diff.divergences += [PSCustomObject]@{
                    type     = "HASH_MISMATCH"
                    path     = $key
                    found    = $f
                    expected = $exp
                }
            }
            $expectedMap.Remove($key)
        }
    }

    foreach ($key in $expectedMap.Keys) {
        $diff.summary.missingInRuntime += $expectedMap[$key]
        $diff.divergences += [PSCustomObject]@{
            type     = "MISSING"
            path     = $key
            found    = $null
            expected = $expectedMap[$key]
        }
    }

    return $diff
}

# 4. CLASSIFICADOR

function Classify-One {
    param($Divergence)

    if ($Divergence.type -eq "UNEXPECTED") {
        $path = ($Divergence.path).ToLower()

        if ($path -match "backup|\.bak") {
            return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.BACKUP; reason = "PadrÃ£o de backup detectado"; confidence = "HIGH" }
        }
        if ($path -match "quarentena|quarantine") {
            return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.QUARENTENA; reason = "PadrÃ£o de quarentena"; confidence = "HIGH" }
        }
        if ($path -match "old|historico|history") {
            return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.HISTORICO; reason = "PadrÃ£o histÃ³rico"; confidence = "MEDIUM" }
        }
        if ($path -match "test|dev|tmp|temp") {
            return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.ARTEFATO_DEV; reason = "Artefato de desenvolvimento"; confidence = "MEDIUM" }
        }
        if ($path -match "memoria|memory") {
            return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.MEMORIA; reason = "Arquivo de memÃ³ria"; confidence = "MEDIUM" }
        }

        return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.ORFAO; reason = "NÃ£o mapeado no manifesto canÃ´nico"; confidence = "LOW" }
    }

    if ($Divergence.type -eq "MISSING") {
        return @{ category = $CATEGORIES.REPARAR; subtype = $null; reason = "Ausente no runtime em relaÃ§Ã£o ao manifesto"; confidence = "MEDIUM" }
    }

    if ($Divergence.type -eq "HASH_MISMATCH") {
        return @{ category = $CATEGORIES.APRIMORAR; subtype = $null; reason = "Hash diverge do canÃ´nico"; confidence = "HIGH" }
    }

    return @{ category = $CATEGORIES.ISOLAR; subtype = $ISOLATE_SUBTYPES.DIVERGENCIA_REAL_SOBERANIA; reason = "ClassificaÃ§Ã£o nÃ£o determinada"; confidence = "LOW" }
}

function Classify-Divergences {
    param($Diff)

    $classified = [PSCustomObject]@{
        timestamp         = (Get-Date).ToUniversalTime().ToString("o")
        byCategory        = @{
            REUTILIZAR = @()
            APRIMORAR  = @()
            INTEGRAR   = @()
            REPARAR    = @()
            ISOLAR     = @()
        }
        byIsolateSubtype  = @{}
        totals            = @{}
        rawCount          = @($Diff.divergences).Count
    }

    foreach ($sub in $ISOLATE_SUBTYPES.Values) {
        $classified.byIsolateSubtype[$sub] = @()
    }

    foreach ($d in @($Diff.divergences)) {
        $decision = Classify-One -Divergence $d

        $item = [PSCustomObject]@{
            divergence = $d
            reason     = $decision.reason
            subtype    = $decision.subtype
            confidence = $decision.confidence
        }

        $classified.byCategory[$decision.category] += $item

        if ($decision.category -eq $CATEGORIES.ISOLAR -and $decision.subtype) {
            $classified.byIsolateSubtype[$decision.subtype] += $d
        }
    }

    foreach ($cat in $classified.byCategory.Keys) {
        $classified.totals[$cat] = @($classified.byCategory[$cat]).Count
    }

    return $classified
}

# 5. CONSOLIDAÃ‡ÃƒO (somente registro)

