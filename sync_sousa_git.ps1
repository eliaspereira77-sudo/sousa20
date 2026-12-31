param(
    [string]$Mensagem = "Atualizacao SOUSA 2.0 - $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
)

$baseDir = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO"
$projetos = @("sousa-connect", "sousa20cronos")

foreach ($proj in $projetos) {
    $caminho = Join-Path $baseDir $proj
    Write-Host "`n=== Sincronizando: $proj ===" -ForegroundColor Cyan

    if (-not (Test-Path $caminho)) {
        Write-Host "[AVISO] Pasta não encontrada: $caminho" -ForegroundColor Yellow
        continue
    }

    if (-not (Test-Path (Join-Path $caminho ".git"))) {
        Write-Host "[AVISO] '$proj' ainda não foi inicializado com git init." -ForegroundColor Yellow
        continue
    }

    Push-Location $caminho
    try {
        $mudancas = git status --porcelain
        if (-not $mudancas) {
            Write-Host "[OK] Nenhuma alteração pendente em $proj." -ForegroundColor DarkGray
            continue
        }

        git add .
        git commit -m $Mensagem
        git push origin main

        if ($LASTEXITCODE -eq 0) {
            Write-Host "[SUCESSO] $proj enviado para o GitHub." -ForegroundColor Green
        } else {
            Write-Host "[ERRO] Falha no push de $proj. Rode 'git pull --rebase' nessa pasta." -ForegroundColor Red
        }
    } finally {
        Pop-Location
    }
}

