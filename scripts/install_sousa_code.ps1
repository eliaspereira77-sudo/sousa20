$ErrorActionPreference = "Stop"
$baseDir = (Split-Path $PSScriptRoot -Parent)

Write-Host "`n[SOUSA 2.0] Iniciando instalacao do SOUSA Code (Regra 0800)..." -ForegroundColor Cyan

if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    Write-Host "[ERRO] Node.js/npm nao encontrado. Instale em https://nodejs.org/ e rode novamente." -ForegroundColor Red
    exit 1
}

Write-Host "[1/4] Instalando @anthropic-ai/claude-code e @musistudio/claude-code-router..." -ForegroundColor Yellow
npm install -g @anthropic-ai/claude-code @musistudio/claude-code-router

Write-Host "[2/4] Configurando roteador 0800 (Zero-Secret)..." -ForegroundColor Yellow
$routerDir = Join-Path $env:USERPROFILE ".claude-code-router"
New-Item -ItemType Directory -Path $routerDir -Force | Out-Null

$configObj = @{
    LOG = $false
    API_TIMEOUT_MS = 600000
    Providers = @(
        @{
            name = "github-models"
            api_base_url = "https://models.inference.ai.azure.com/chat/completions"
            api_key = "`$GITHUB_TOKEN"
            models = @("DeepSeek-R1", "gpt-4o-mini", "Meta-Llama-3.1-405B-Instruct")
        },
        @{
            name = "ollama-local"
            api_base_url = "http://localhost:11434/v1/chat/completions"
            api_key = "ollama"
            models = @("qwen2.5-coder:7b")
        },
        @{
            name = "sousa-gateway"
            api_base_url = "http://127.0.0.1:8080/v1/chat/completions"
            api_key = "sousa-0800"
            models = @("sousa-cascade-auto")
        }
    )
    Router = @{
        default = "github-models,gpt-4o-mini"
        think = "github-models,DeepSeek-R1"
        background = "ollama-local,qwen2.5-coder:7b"
        longContext = "github-models,gpt-4o-mini"
    }
}

$configObj | ConvertTo-Json -Depth 6 | Set-Content -Path (Join-Path $routerDir "config.json") -Encoding UTF8

Write-Host "[3/4] Verificando GITHUB_TOKEN..." -ForegroundColor Yellow
if (-not $env:GITHUB_TOKEN) {
    Write-Host "[AVISO] Variavel GITHUB_TOKEN ainda nao definida." -ForegroundColor Magenta
    Write-Host '        Defina com: setx GITHUB_TOKEN "ghp_SEU_TOKEN_AQUI"' -ForegroundColor Gray
} else {
    Write-Host "[OK] GITHUB_TOKEN detectado no ambiente." -ForegroundColor Green
}

Write-Host "[4/4] Registrando atalho 'sousa-code' no PowerShell..." -ForegroundColor Yellow
$profileDir = Split-Path $PROFILE -Parent
if (-not (Test-Path $profileDir)) { New-Item -ItemType Directory -Path $profileDir -Force | Out-Null }
if (-not (Test-Path $PROFILE)) { New-Item -ItemType File -Path $PROFILE -Force | Out-Null }

$profileContent = Get-Content $PROFILE -Raw -ErrorAction SilentlyContinue
if ($profileContent -notmatch "function sousa-code") {
    $funcBlock = "`n# Atalho SOUSA 2.0 - Free Claude Code (Regra 0800)`nfunction sousa-code {`n    Set-Location `"$baseDir`"`n    ccr code`n}`n"
    Add-Content -Path $PROFILE -Value $funcBlock -Encoding UTF8
    Write-Host "[OK] Atalho 'sousa-code' adicionado ao perfil." -ForegroundColor Green
} else {
    Write-Host "[OK] Atalho 'sousa-code' ja existe no perfil." -ForegroundColor Green
}

Write-Host "`n[CONCLUIDO] Feche e reabra o PowerShell (ou rode '. `$PROFILE') e digite: sousa-code" -ForegroundColor Cyan
