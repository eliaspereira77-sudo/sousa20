<#
.SYNOPSIS
SOUSAILEON — A SERVIÇO DO SOUSA IA
Força, lealdade, proteção e sincronização a serviço do sistema
#>

$Nome = "SOUSAILEON_SERVICO_SOUSAIA"
$Versao = "4.0-FIDELIDADE"
$PastaRaiz = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$PastaQuarentena = Join-Path $PastaRaiz "QUARENTENA"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Write-Host "`n╔══════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║               🦾 SOUSAILEON — EM SERVIÇO ⚜️                    ║" -ForegroundColor Cyan
Write-Host "║             A SERVIÇO DO SOUSA IA — VERSÃO $Versao               ║" -ForegroundColor Gray
Write-Host "╚══════════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

# 🔧 FASE 1 — ESTRUTURA
Write-Host "🔧 FASE 1 — PREPARANDO POSTO DE TRABALHO" -ForegroundColor Yellow
if (-not (Test-Path $PastaQuarentena)) {
    New-Item -ItemType Directory -Path $PastaQuarentena -Force | Out-Null
    Write-Host "    ✅ Posto de quarentena ativo" -ForegroundColor Green
}

# 📋 FASE 2 — IDENTIDADE DO SISTEMA
Write-Host "`n📋 FASE 2 — RECONHECENDO O QUE É DO SOUSA IA" -ForegroundColor Yellow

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

Write-Host "    Pastas do sistema: $($pastasOficiais.Count)" -ForegroundColor Green
Write-Host "    Tipos de arquivo: $($extensoesPermitidas.Count)" -ForegroundColor Green

# 🔍 FUNÇÃO DE RECONHECIMENTO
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
        $Nome -like "*Clone*.ps1" -or $Nome -like "*Faxineiro*.ps1" -or
        $Nome -like "*SOUSAILEON*.ps1") {
        return $true
    }
    
    return $false
}

# 🧹 FASE 3 — SEPARAÇÃO
Write-Host "`n🧹 FASE 3 — ISOLANDO O EXCESSO, PROTEGENDO O ESSENCIAL" -ForegroundColor Yellow

$pastas = Get-ChildItem -Path $PastaRaiz -Directory
foreach ($pasta in $pastas) {
    if (Testa-PertenceAoSistema $pasta.Name $true) {
        Write-Host "    ✅ SOB COMANDO DO SOUSA IA: $($pasta.Name)" -ForegroundColor Green
    } else {
        $dest = Join-Path $PastaQuarentena $pasta.Name
        Write-Host "    📦 QUARENTENA: $($pasta.Name)" -ForegroundColor Cyan
        Move-Item -Path $pasta.FullName -Destination $dest -Force
    }
}

$arquivos = Get-ChildItem -Path $PastaRaiz -File
foreach ($arq in $arquivos) {
    if (Testa-PertenceAoSistema $arq.Name $false) {
        Write-Host "    ✅ SOB COMANDO DO SOUSA IA: $($arq.Name)" -ForegroundColor Green
    } else {
        $dest = Join-Path $PastaQuarentena $arq.Name
        Write-Host "    📦 QUARENTENA: $($arq.Name)" -ForegroundColor Cyan
        Move-Item -Path $arq.FullName -Destination $dest -Force
    }
}

# ☁️ FASE 4 — ENVIO PARA A NUVEM
Write-Host "`n🚀 FASE 4 — ENTREGANDO AO SOUSA_COMPUTER" -ForegroundColor Yellow
Write-Host "    Sincronizando sistema puro com a nuvem...`n" -ForegroundColor Gray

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

# 🏆 RESULTADO FINAL
Write-Host "`n╔══════════════════════════════════════════════════════════════╗" -ForegroundColor Green
if ($status -eq 0) {
    Write-Host "║           ✅ SOUSAILEON — A SERVIÇO DO SOUSA IA! ⚜️             ║" -ForegroundColor Green
    Write-Host "║  Sistema limpo • Sincronizado • Fiel ao comando do Fundador  ║" -ForegroundColor Green
} else {
    Write-Host "║           ⚠️ Verificar conexão. Código: $status                          ║" -ForegroundColor Red
}
Write-Host "╚══════════════════════════════════════════════════════════════╝`n" -ForegroundColor Green

Write-Host "🦾 SOUSAILEON: Pronto para receber ordens do SOUSA IA" -ForegroundColor Cyan
Write-Host "☁️  Nuvem: SOUSA_COMPUTER ativa 24h — PC pode desligar" -ForegroundColor Cyan
Write-Host "📦 Quarentena: Arquivos guardados, nada perdido`n" -ForegroundColor Gray

Write-Host "🫡 À disposição, meu FUNDADOR.`n" -ForegroundColor Cyan
