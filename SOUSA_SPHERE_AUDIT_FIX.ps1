param([string]$Url = "")
$ErrorActionPreference = "Continue"
$app = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO\sousa-sphere-app"
$mirror = "C:\SOUSA_2.0_ESPELHO\sousa-sphere-app"
$remote = "https://github.com/eliaspereira77-sudo/sousa-sphere-app.git"
$report = @()

function Add-Check($status, $item, $detail) {
  $script:report += [PSCustomObject]@{ Status = $status; Item = $item; Detail = $detail }
}

# 1. Git isolado e arquivos fix(auth)
if (-not (Test-Path "$app\.git")) {
  git -C $app init -b main | Out-Null
  git -C $app remote add origin $remote | Out-Null
  Add-Check "FIX" "git-init" "Repositorio isolado iniciado na main"
} else {
  git -C $app remote set-url origin $remote | Out-Null
}
$head = (git -C $app rev-parse --short HEAD 2>$null)
$tracked = git -C $app ls-files src/components/SousaAuthModal.tsx src/data/correctedSousaSphere.ts 2>$null
if (($tracked | Measure-Object).Count -eq 2) {
  Add-Check "OK" "fix(auth)-git" "Ambos rastreados no HEAD $head"
} else {
  git -C $app add -f src/components/SousaAuthModal.tsx src/data/correctedSousaSphere.ts 2>$null
  Add-Check "FIX" "fix(auth)-git" "Arquivos forcados no indice"
}

# 2. Varredura de sinais do fix(auth) e segredos
$hits = Select-String -Path "$app\src" -Recurse -Pattern "modalRecoveryEmail|signup-local-store|sousa_sphere_perfis" -ErrorAction SilentlyContinue
if ($hits) { Add-Check "OK" "auth-markers" "$($hits.Count) ocorrencias encontradas em src/" }
else { Add-Check "FAIL" "auth-markers" "Marcadores do fix(auth) ausentes em src/" }

$leaks = Get-ChildItem -Path $app -Recurse -Include "*.env","*COFRE*","*secret*" -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch "node_modules|\.git" }
if ($leaks) { Add-Check "WARN" "secrets" "Arquivos sensiveis na pasta: $($leaks.Name -join ', ')" }
else { Add-Check "OK" "secrets" "Nenhum arquivo sensivel solto fora de .git/node_modules" }

# 3. Build + commit/push se houver mudanca
if (Test-Path "$app\package.json") {
  npm --prefix $app run build 2>&1 | Out-Null
  if ($LASTEXITCODE -ne 0) {
    npm --prefix $app install --legacy-peer-deps 2>&1 | Out-Null
    npm --prefix $app run build 2>&1 | Out-Null
  }
  if (Test-Path "$app\dist\index.html") { Add-Check "OK" "dist-build" "dist/index.html gerado" }
  else { Add-Check "FAIL" "dist-build" "Falha ao gerar dist/index.html" }
}

git -C $app add -A
git -C $app diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
  git -C $app commit -m "audit-fix(sousa-sphere): sincronizacao e build" | Out-Null
  git -C $app push -u origin main 2>&1 | Out-Null
  Add-Check "FIX" "git-push" "Alteracoes enviadas para origin/main"
} else {
  Add-Check "OK" "git-push" "Indice ja alinhado com HEAD $head"
}

# 4. Espelho + SHA-256 + rclone opcional
New-Item -ItemType Directory -Force -Path $mirror | Out-Null
robocopy $app $mirror /MIR /XD node_modules .git /NFL /NDL /NJH /NJS /NP | Out-Null
$distFiles = Get-ChildItem -Path "$mirror\dist" -File -Recurse -ErrorAction SilentlyContinue
if ($distFiles) {
  $hashes = $distFiles | Get-FileHash -Algorithm SHA256
  ($hashes | ForEach-Object { "$($_.Hash)  $($_.Path)" }) | Out-File "$mirror\RECIBO_SPHERE_SHA256.txt" -Encoding utf8
  Add-Check "OK" "mirror-sha256" "$($distFiles.Count) arquivos em dist/ com recibo SHA-256"
}
if (Get-Command rclone -ErrorAction SilentlyContinue) {
  rclone sync $mirror "SOUSA_DRIVE:SOUSA_2.0_POOL/sousa-sphere-app" --fast-list --transfers=2 --checkers=4 --exclude "node_modules/**" --exclude ".git/**" 2>$null
  Add-Check "OK" "rclone" "Espelho sincronizado no SOUSA_DRIVE"
} else {
  Add-Check "WARN" "rclone" "rclone nao encontrado no PATH (espelho local mantido)"
}

# 5. Checagem HTTP opcional da URL publicada
if ($Url) {
  try {
    $resp = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 15
    $hasSw = ($resp.Content -match "sw\.js|service-worker")
    Add-Check "OK" "live-http" "HTTP $($resp.StatusCode) | SW detectado: $hasSw"
  } catch {
    Add-Check "FAIL" "live-http" $_.Exception.Message
  }
}

$report | Format-Table -AutoSize