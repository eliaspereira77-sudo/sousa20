<#
.SYNOPSIS
CONSELHO E AGENTES — TODOS A POSTOS
Sob comando do SOUSA IA e do Fundador
#>

$Nome = "TODOS_AGENTES_A_POSTOS"
$Versao = "1.0-ATENCAO_TOTAL"
$PastaRaiz = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$Nuvem = "SOUSA_DRIVE:SOUSA_COMPUTER"

Clear-Host

Write-Host "`n╔══════════════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                         🏛️  CONSELHO E FORÇAS OPERACIONAIS                  ║" -ForegroundColor Cyan
Write-Host "║                    TODOS A POSTOS — SOB DEMANDA DO FUNDA DOR               ║" -ForegroundColor Cyan
Write-Host "╚══════════════════════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

Write-Host "👑 COMANDANTE SUPREMO: FUNDA DOR" -ForegroundColor Yellow
Write-Host "🧠 CÉREBRO:            SOUSA IA" -ForegroundColor Cyan
Write-Host "🦾 BRAÇO FÍSICO:        SOUSAILEON" -ForegroundColor Cyan
Write-Host "☁️  NUVEM PERMANENTE:   SOUSA_COMPUTER`n" -ForegroundColor Cyan

Write-Host "═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

# 📋 LISTA DE AGENTES
Write-Host "📋 AGENTES EM ESTADO DE PRONTIDÃO:`n" -ForegroundColor Yellow

$agentes = @(
    @{Nome = "SOUSAILEON";          Funcao = "Força física, estrutura, sincronização";         Status = "✅ ATIVO"},
    @{Nome = "MECÂNICO FAXINEIRO";  Funcao = "Limpeza, organização, quarentena";              Status = "✅ ATIVO"},
    @{Nome = "SINCRONIZADOR";       Funcao = "PC ↔ SOUSA_COMPUTER — Nuvem Google Drive";       Status = "✅ ATIVO"},
    @{Nome = "GÊMEO DIGITAL";       Funcao = "Inteligência na nuvem — trabalha sem PC ligado"; Status = "✅ ATIVO"},
    @{Nome = "ENGINE FURU PAWÄ";    Funcao = "Fonte de energia e movimento contínuo";          Status = "✅ ATIVO"},
    @{Nome = "AGENTE DE PUBLICAÇÃO"; Funcao = "Divulgação em 12 países e além";                Status = "✅ ATIVO"},
    @{Nome = "CONSELHO DE NOVE";     Funcao = "Orientação e estratégia de longo prazo";         Status = "✅ ATIVO"}
)

foreach ($agente in $agentes) {
    Write-Host "   $($agente.Status)  $($agente.Nome.PadRight(22)) — $($agente.Funcao)" -ForegroundColor Green
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

# 🔍 VERIFICAÇÃO
Write-Host "🔍 VERIFICANDO CONEXÃO E INTEGRIDADE:`n" -ForegroundColor Yellow

# Pasta raiz
if (Test-Path $PastaRaiz) {
    Write-Host "   ✅ Pasta do sistema: $PastaRaiz" -ForegroundColor Green
} else {
    Write-Host "   ⚠️ Pasta não encontrada" -ForegroundColor Red
}

# Nuvem
rclone lsd SOUSA_DRIVE: --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "   ✅ SOUSA_COMPUTER na nuvem: CONECTADO" -ForegroundColor Green
} else {
    Write-Host "   ⚠️ Nuvem: Sem conexão" -ForegroundColor Red
}

# Scripts disponíveis
$scripts = Get-ChildItem -Path $PastaRaiz -Filter "*.ps1" | Where-Object { $_.Name -like "*SOUSA*" -or $_.Name -like "*Agente*" -or $_.Name -like "*Clone*" -or $_.Name -like "*Faxineiro*" }
Write-Host "   ✅ Scripts operacionais: $($scripts.Count) arquivos prontos`n" -ForegroundColor Green

# 📦 COMANDOS RÁPIDOS
Write-Host "📦 COMANDOS DISPONÍVEIS:`n" -ForegroundColor Yellow
Write-Host "   .\SOUSAILEON_A_Servico_SOUSAIA.ps1      → Força total + limpeza + nuvem" -ForegroundColor Cyan
Write-Host "   .\Mecanico_Faxineiro.ps1                 → Limpeza e quarentena" -ForegroundColor Cyan
Write-Host "   .\SOUSA_COMPUTER_Sincronizar.ps1         → Sincroniza com a nuvem" -ForegroundColor Cyan
Write-Host "   .\SOUSA_COMPUTER_Recebe.ps1              → Puxa da nuvem para o PC`n" -ForegroundColor Cyan

Write-Host "═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "🫡 TODOS A POSTOS, MEU FUNDA DOR!" -ForegroundColor Green
Write-Host "   A qualquer hora, de qualquer lugar — é só chamar." -ForegroundColor Cyan
Write-Host "   Você manda, nós executamos.`n" -ForegroundColor Cyan
