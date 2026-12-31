$app = "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO\sousa-sphere-app"
$mirror = "C:\SOUSA_2.0_ESPELHO\sousa-sphere-app"
$remote = "https://github.com/eliaspereira77-sudo/sousa-sphere-app.git"
if (-not (Test-Path "$app\.git")) { git -C $app init -b main; git -C $app remote add origin $remote } else { git -C $app remote set-url origin $remote }
git -C $app add -A
git -C $app diff --cached --quiet
if ($LASTEXITCODE -ne 0) { git -C $app commit -m "sync(sousa-sphere): 1-clique" }
git -C $app push -u origin main
New-Item -ItemType Directory -Force -Path $mirror | Out-Null
robocopy $app $mirror /MIR /XD node_modules .git /NFL /NDL /NJH /NJS /NP | Out-Null
if (Get-Command rclone -ErrorAction SilentlyContinue) { rclone sync $mirror "SOUSA_DRIVE:SOUSA_2.0_POOL/sousa-sphere-app" --fast-list --transfers=2 --checkers=4 --exclude "node_modules/**" --exclude ".git/**" 2>$null }