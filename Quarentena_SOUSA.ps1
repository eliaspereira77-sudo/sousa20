<#
.SYNOPSIS
SOUSA 2.0 — QUARENTENA
Move arquivos que não fazem parte para pasta separada
Mantém só o essencial no sistema principal
#>

$Nome = "QUARENTENA_SOUSA"
$PastaRaiz = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$PastaQuarentena = Join-Path $PastaRaiz "QUARENTENA"
$PastaSistema = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Write-Host "`n🛡️  $Nome — INICIANDO" -ForegroundColor Cyan
Write-Host "📂 Sistema: $PastaSistema"
Write-Host "📦 Quarentena: $PastaQuarentena`n"

# Cria pasta de quarentena se não existir
if (-not (Test-Path $PastaQuarentena)) {
    New-Item -ItemType Directory -Path $PastaQuarentena -Force | Out-Null
    Write-Host "✅ Pasta de Quarentena criada`n" -ForegroundColor Green
}

# Lista de caminhos que PERTENCEM ao SOUSA 2.0
$incluir = @(
    "marketingskills",
    "skills",
    ".agents",
    "SOUSA_2.0",
    "*.ps1",
    "*.json",
    "*.md",
    "*.txt",
    "*.py",
    "*.sh",
    "*.js",
    "*.html",
    "*.css",
    "*.env"
)

Write-Host "🔍 Verificando arquivos na raiz...`n" -ForegroundColor Yellow

# Processa cada item na pasta raiz
$itens = Get-ChildItem -Path $PastaRaiz -Directory
foreach ($item in $itens) {
    # Ignora a própria quarentena
    if ($item.Name -eq "QUARENTENA") { continue }
    
    $pertence = $false
    foreach ($padrao in $incluir) {
        if ($item.Name -like $padrao -or $item.FullName -like "*\$padrao") {
            $pertence = $true
            break
        }
    }
    
    if (-not $pertence) {
        $destino = Join-Path $PastaQuarentena $item.Name
        Write-Host "📦 Quarentena: $($item.Name)" -ForegroundColor Cyan
        Move-Item -Path $item.FullName -Destination $destino -Force
    }
}

# Processa arquivos soltos na raiz
$arquivos = Get-ChildItem -Path $PastaRaiz -File
foreach ($arq in $arquivos) {
    $pertence = $false
    foreach ($padrao in $incluir) {
        if ($arq.Name -like $padrao) {
            $pertence = $true
            break
        }
    }
    
    if (-not $pertence -and $arq.DirectoryName -eq $PastaRaiz) {
        $destino = Join-Path $PastaQuarentena $arq.Name
        Write-Host "📦 Quarentena: $($arq.Name)" -ForegroundColor Cyan
        Move-Item -Path $arq.FullName -Destination $destino -Force
    }
}

Write-Host "`n✅ QUARENTENA CONCLUÍDA!" -ForegroundColor Green
Write-Host "📂 Sistema limpo — só SOUSA 2.0 permanece"
Write-Host "📦 Arquivos separados em: $PastaQuarentena`n"

# Agora sincroniza só o que ficou (sistema limpo)
Write-Host "☁️  Enviando sistema limpo para SOUSA_COMPUTER...`n" -ForegroundColor Cyan

rclone sync $PastaSistema $Nuvem `
  --progress `
  --exclude "QUARENTENA/**" `
  --exclude "OneDrive/**" `
  --exclude "node_modules/**" `
  --exclude ".git/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --resilient

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ SINCRONIZAÇÃO FINALIZADA — Sistema puro na nuvem!" -ForegroundColor Green
} else {
    Write-Host "`n⚠️ Código: $LASTEXITCODE" -ForegroundColor Red
}
