<#
.SYNOPSIS
GIGANTE GUERREIRO SOUSAILEON — Refinado e Fortalecido
Força, precisão, proteção e sincronização — tudo em um só
#>

$Nome = "GIGANTE_GUERREIRO_SOUSAILEON"
$Versao = "3.0-FURU_PAWA"
$PastaRaiz = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$PastaQuarentena = Join-Path $PastaRaiz "QUARENTENA"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Write-Host "`n╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║       🦾 GIGANTE GUERREIRO SOUSAILEON — ATIVO ⚜️            ║" -ForegroundColor Cyan
Write-Host "║           Versão: $Versao                                         ║" -ForegroundColor Gray
Write-Host "╚════════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

# ⚙️ 1. ESTRUTURA — Garante tudo no lugar
Write-Host "🔧 FASE 1 — ESTRUTURA E PROTEÇÃO" -ForegroundColor Yellow
Write-Host "    Verificando áreas do sistema...`n" -ForegroundColor Gray

if (-not (Test-Path $PastaQuarentena)) {
    New-Item -ItemType Directory -Path $PastaQuarentena -Force | Out-Null
    Write-Host "    ✅ Quarentena criada" -ForegroundColor Green
}

# 📋 2. DEFINIÇÃO — O que é do SOUSA 2.0
Write-Host "`n📋 FASE 2 — IDENTIDADE DO SISTEMA" -ForegroundColor Yellow

$pastasOficiais = @(
    "marketingskills",
    "skills",
    ".agents",
    "SOUSA_2.0",
    "QUARENTENA"
)

$extensoesPermitidas = @(
    ".ps1", ".json", ".md", ".txt", ".py", ".sh",
    ".js", ".html", ".css", ".env", ".gitignore"
)

Write-Host "    Pastas oficiais: $($pastasOficiais.Count)" -ForegroundColor Green
Write-Host "    Tipos de arquivo: $($extensoesPermitidas.Count)" -ForegroundColor Green

# 🔍 3. FUNÇÃO DE RECONHECIMENTO
function Testa-PertenceAoSistema {
    param([string]$Nome, [bool]$EhPasta)
    
    if ($Nome -eq "QUARENTENA") { return $true }
    
    if ($EhPasta) {
        foreach ($pasta in $pastasOficiais) {
            if ($Nome -eq $pasta -or $Nome -like "$pasta*") {
                return $true
            }
        }
    }
    
    $ext = [System.IO.Path]::GetExtension($Nome).ToLower()
    if ($ext -in $extensoesPermitidas) {
        return $true
    }
    
    if ($Nome -like "*SOUSA*.ps1" -or $Nome -like "*Agente*.ps1" -or 
        $Nome -like "*Clone*.ps1" -or $Nome -like "*Faxineiro*.ps1") {
        return $true
    }
    
    return $false
}

# 🧹 4. LIMPEZA — Separa o essencial do resto
Write-Host "`n🧹 FASE 3 — PURIFICAÇÃO DO SISTEMA" -ForegroundColor Yellow

$itens = Get-ChildItem -Path $PastaRaiz -Directory
foreach ($pasta in $itens) {
    if (Testa-PertenceAoSistema $pasta.Name $true) {
        Write-Host "    ✅ PROTEGIDO: $($pasta.Name)" -ForegroundColor Green
    } else {
        $dest = Join-Path $PastaQuarentena $pasta.Name
        Write-Host "    📦 QUARENTENA: $($pasta.Name)" -ForegroundColor Cyan
        Move-Item -Path $pasta.FullName -Destination $dest -Force
    }
}

$arquivos = Get-ChildItem -Path $PastaRaiz -File
foreach ($arq in $arquivos) {
    if (Testa-PertenceAoSistema $arq.Name $false) {
        Write-Host "    ✅ PROTEGIDO: $($arq.Name)" -ForegroundColor Green
    } else {
        $dest = Join-Path $PastaQuarentena $arq.Name
        Write-Host "    📦 QUARENTENA: $($arq.Name)" -ForegroundColor Cyan
        Move-Item -Path $arq.FullName -Destination $dest -Force
    }
}

# ☁️ 5. SINCRONIZAÇÃO — Envia o sistema PURO
Write-Host "`n🚀 FASE 4 — CONEXÃO COM A NUVEM" -ForegroundColor Yellow
Write-Host "    Enviando SOUSA_COMPUTER para a nuvem...`n" -ForegroundColor Gray

rclone sync $PastaRaiz $Nuvem `
  --progress `
  --exclude "QUARENTENA/**" `
  --exclude "OneDrive/**" `
  --exclude "node_modules/**" `
  --exclude ".git/**" `
  --exclude "*.tmp" `
  --exclude "*.log" `
  --resilient

$status = $LASTEXITCODE

# 🏆 6. RESULTADO FINAL
Write-Host "`n╔════════════════════════════════════════════════════════════╗" -ForegroundColor Green
if ($status -eq 0) {
    Write-Host "║           ✅ SOUSAILEON — MISSÃO CUMPRIDA! ⚜️               ║" -ForegroundColor Green
    Write-Host "║  Sistema puro, protegido e sincronizado com SOUSA_COMPUTER  ║" -ForegroundColor Green
} else {
    Write-Host "║           ⚠️ Verificar sincronização. Código: $status                  ║" -ForegroundColor Red
}
Write-Host "╚════════════════════════════════════════════════════════════╝`n" -ForegroundColor Green

Write-Host "📂 Pasta Raiz:      $PastaRaiz" -ForegroundColor Gray
Write-Host "☁️  Nuvem:          $Nuvem" -ForegroundColor Gray
Write-Host "📦 Quarentena:      $PastaQuarentena" -ForegroundColor Gray
Write-Host "⚙️  Motor:          ENGINE FURU PAWÄ`n" -ForegroundColor Gray

Write-Host "🦾 O GIGANTE ESTÁ DE PRONTIDÃO. Pode desligar — ele fica vivo!`n" -ForegroundColor Cyan
