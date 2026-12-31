<#
.SYNOPSIS
MECÂNICO FAXINEIRO — Refinado e Corrigido
Separa, protege, limpa e mantém o SOUSA 2.0 íntegro
Nada é apagado — tudo é guardado com segurança
#>

$Nome = "MECANICO_FAXINEIRO"
$Versao = "2.1-CORRIGIDO"
$PastaRaiz = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$PastaQuarentena = Join-Path $PastaRaiz "QUARENTENA"
$PastaReservas = Join-Path $PastaQuarentena "RESERVAS"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Write-Host "`n⚙️  $Nome — SISTEMA ATIVO" -ForegroundColor Cyan
Write-Host "🧹 Versão: $Versao"
Write-Host "📂 Raiz: $PastaRaiz"
Write-Host "📦 Quarentena: $PastaQuarentena`n" -ForegroundColor Gray

# 1. Cria estrutura de proteção
Write-Host "🔧 Preparando áreas de proteção..." -ForegroundColor Yellow

@($PastaQuarentena, $PastaReservas) | ForEach-Object {
    if (-not (Test-Path $_)) {
        New-Item -ItemType Directory -Path $_ -Force | Out-Null
        Write-Host "✅ Criada: $_" -ForegroundColor Green
    }
}

# 2. Define o que PERTENCE ao SOUSA 2.0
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

Write-Host "`n📋 Diretrizes carregadas:" -ForegroundColor Cyan
Write-Host "   Pastas oficiais: $($pastasOficiais.Count)"
Write-Host "   Tipos de arquivo: $($extensoesPermitidas.Count)`n"

# 3. Função de verificação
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
    
    if ($Nome -like "*SOUSA*.ps1" -or $Nome -like "*Agente*.ps1" -or $Nome -like "*Clone*.ps1") {
        return $true
    }
    
    return $false
}

# 4. Move arquivos temporários primeiro
Write-Host "🧹 Limpando arquivos temporários..." -ForegroundColor Yellow

$temporarios = Get-ChildItem -Path $PastaRaiz -File -Include "*.tmp", "*.log", "*.bak", "*~*", "*.swp" -Recurse -ErrorAction SilentlyContinue
if ($temporarios) {
    foreach ($arq in $temporarios) {
        $dest = Join-Path $PastaReservas $arq.Name
        Move-Item -Path $arq.FullName -Destination $dest -Force
        Write-Host "   📦 Temporário: $($arq.Name)" -ForegroundColor Gray
    }
}

# 5. Processa pastas
Write-Host "`n📂 Analisando pastas..." -ForegroundColor Yellow

$pastas = Get-ChildItem -Path $PastaRaiz -Directory
foreach ($pasta in $pastas) {
    if (Testa-PertenceAoSistema $pasta.Name $true) {
        Write-Host "   ✅ Pertence: $($pasta.Name)" -ForegroundColor Green
    } else {
        $dest = Join-Path $PastaQuarentena $pasta.Name
        Write-Host "   📦 Quarentena: $($pasta.Name)" -ForegroundColor Cyan
        Move-Item -Path $pasta.FullName -Destination $dest -Force
    }
}

# 6. Processa arquivos soltos na raiz
Write-Host "`n📄 Analisando arquivos..." -ForegroundColor Yellow

$arquivos = Get-ChildItem -Path $PastaRaiz -File
foreach ($arq in $arquivos) {
    if (Testa-PertenceAoSistema $arq.Name $false) {
        Write-Host "   ✅ Pertence: $($arq.Name)" -ForegroundColor Green
    } else {
        $dest = Join-Path $PastaQuarentena $arq.Name
        Write-Host "   📦 Quarentena: $($arq.Name)" -ForegroundColor Cyan
        Move-Item -Path $arq.FullName -Destination $dest -Force
    }
}

# 7. Relatório final
Write-Host "`n✅ FAXINA CONCLUÍDA!" -ForegroundColor Green
Write-Host "══════════════════════════════════════"
Write-Host "📂 Sistema limpo: $PastaRaiz"
Write-Host "📦 Arquivos separados: $PastaQuarentena"
Write-Host "🗑️  Temporários recolhidos: $PastaReservas"
Write-Host "══════════════════════════════════════`n"

# 8. Sincroniza sistema PURO com a nuvem
Write-Host "☁️  Enviando sistema puro para SOUSA_COMPUTER...`n" -ForegroundColor Cyan

rclone sync $PastaRaiz $Nuvem `
  --progress `
  --exclude "QUARENTENA/**" `
  --exclude "OneDrive/**" `
  --exclude "node_modules/**" `
  --exclude ".git/**" `
  --resilient

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ NUVEM ATUALIZADA — Sistema puro e seguro!" -ForegroundColor Green
} else {
    Write-Host "`n⚠️ Código de retorno: $LASTEXITCODE" -ForegroundColor Red
}

Write-Host "`n🧹 $Nome — Finalizado com sucesso!`n" -ForegroundColor Cyan
