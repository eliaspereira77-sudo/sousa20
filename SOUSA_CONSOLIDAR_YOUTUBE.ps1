#Requires -Version 5.1
param(
    [string]$Ativo = "TODOS",
    [switch]$ForcarNovoLoginOAuth
)
$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Clear-Host
Write-Host "==============================================================================" -ForegroundColor Cyan
Write-Host "   SOUSA 2.0 - DISPARADOR SOBERANO YOUTUBE (v3.3 AUTO-INSTALADO)" -ForegroundColor Yellow
Write-Host "   Norma Executar != Concluir | Canal: @EliasPereiradeSousa1977" -ForegroundColor Cyan
Write-Host "==============================================================================" -ForegroundColor Cyan

$PastaProducao = (Get-Location).Path
foreach ($sub in @("00_TUNEL_SOUSA","01_DESKTOP_LOCAL","03_AUDIO_VOZ_MESTRE","04_SCRIPTS_RUNNER","07_LOG\SOUSAILEON")) {
    $c = Join-Path $PastaProducao $sub
    if (-not (Test-Path -LiteralPath $c)) { New-Item -ItemType Directory -Path $c -Force | Out-Null }
}
$PastaTunel = Join-Path $PastaProducao "00_TUNEL_SOUSA"
$PastaLog = Join-Path $PastaProducao "07_LOG\SOUSAILEON"
$ArquivoToken = Join-Path $PastaProducao "token_youtube.json"
$ArquivoHistorico = Join-Path $PastaLog "YOUTUBE_PUBLICACOES_HOMOLOGADAS.json"

$BioRodape = "`n`n---`nSobre o Autor: Elias Pereira de Sousa (Ele/dele) - Developer em EMEF Dionisio Lima (sob gestao e incentivo da Gestora Olga Dias Lima), Itinga do Para, Dom Eliseu - PA. Academico de ADS na UNOPAR e membro do Google Developer Program.`nBlog Tecnologia Viva: https://eliaspereiradesousa77.blogspot.com`nInstagram: https://www.instagram.com/eliasdesousa1977/ | https://www.instagram.com/pereiradesousaelias/`nYouTube: https://www.youtube.com/@EliasPereiradeSousa1977`nKwai: https://k.kwai.com/u/@ELIASNOSTALGIA/CVvZTGEb | TikTok: https://www.tiktok.com/@elias.sousa108"

$FilaVideos = @(
    @{ Chave="SHORTS_DIA8_PYTHON_DO_ZERO"; Arquivo="video_dia8_python_do_zero_shorts.mp4"; DriveId="14bCbGLJnfnA1aBnUIyJrRE6pm2XicntY"; Titulo="APRENDA PYTHON RESOLVENDO PROBLEMAS REAIS! #shorts #python #ads"; Descricao="5 scripts uteis em Python com menos de 15 linhas para automatizar tarefas no computador sem gastar nada!" + $BioRodape; Tags=@("python do zero","scripts python","ads","tecnologia viva","sousa 2.0","elias pereira de sousa"); CategoriaId="28" },
    @{ Chave="SHORTS_DIA7_GADGETS_SETUP"; Arquivo="video_dia7_gadgets_home_office_shorts.mp4"; DriveId="1wtYQFZxaf5mjzCu_ncIEnZ913IBZzZ3a"; Titulo="PARE DE GASTAR RIOS DE DINHEIRO NO SEU SETUP! #shorts #setup #tech"; Descricao="Top 3 gadgets uteis de tecnologia por menos de R$ 50 para montar seu escritorio em casa com ergonomia!" + $BioRodape; Tags=@("gadgets baratos","setup home office","tecnologia viva","sousa 2.0","elias pereira de sousa"); CategoriaId="28" },
    @{ Chave="SHORTS_DIA7_ASSISTENTE_IA_LOCAL"; Arquivo="video_dia7_assistente_ia_local_shorts.mp4"; DriveId="1kz03xuL6nFzLrWwfVzW9oDsZjkXyQ02Y"; Titulo="MONTE SEU ASSISTENTE DE IA LOCAL SEM PAGAR MENSALIDADE! #shorts"; Descricao="Aprenda a rodar modelos abertos de IA no computador e celular 100% offline (Regra 0800)!" + $BioRodape; Tags=@("assistente ia local","ia gratis","open source","tecnologia viva","sousa 2.0"); CategoriaId="28" },
    @{ Chave="SHORTS_DIA6_AUTOMACAO_NOCODE"; Arquivo="video_dia6_automacao_nocode_shorts.mp4"; DriveId="1nqAcQ9ilGqurCyVOWl5NyPie_302pNwz"; Titulo="PARE DE ENVIAR ARQUIVOS PRO SEU PROPRIO WHATSAPP! #shorts"; Descricao="Conecte seu celular ao PC e automatize tarefas sem codigo e sem pagar mensalidade em dolar!" + $BioRodape; Tags=@("automacao sem codigo","celular e pc","tecnologia viva","sousa 2.0"); CategoriaId="28" },
    @{ Chave="SHORTS_DIA5_IMAGENS_IA_GRATIS"; Arquivo="video_dia5_imagens_ia_gratis_shorts.mp4"; DriveId="1GR3-UkeC0xbVQsChxljFOGuKzdqaso-j"; Titulo="PARE DE PAGAR PELO MIDJOURNEY EM 2026! #shorts"; Descricao="Crie imagens hiper-realistas 4K com Flux.1 e ferramentas gratuitas passo a passo!" + $BioRodape; Tags=@("imagens ia gratis","flux 1","tecnologia viva","sousa 2.0"); CategoriaId="28" },
    @{ Chave="SHORTS_TESTE_PERFIL_PRINCIPAL_V2"; Arquivo="video_autonomo_youtube_shorts.mp4"; DriveId="1rTdzl4cs17O20NTNwcHhpYrLK4n_xgkH"; Titulo="AUTOMACAO DE IA NO CELULAR A CUSTO ZERO! #shorts #tecnologiaviva #sousa20"; Descricao="Seu smartphone e a cabine de comando; o Gemeo Digital executa na nuvem com o Robo SOUSAILEON!" + $BioRodape; Tags=@("gemeo digital","ia no celular","sousa 2.0","tecnologia viva"); CategoriaId="28" },
    @{ Chave="SHORTS_1_SHAKA_SEGREDO"; Arquivo="shaka_de_virgem_shorts.mp4"; DriveId="1b33Z3nGdMMGuXMeTIJdUnQjv2pilQ1bI"; Titulo="O SEGREDO TERRIVEL DE SHAKA DE VIRGEM! #shorts #saintseiya #cdz"; Descricao="A verdade por tras do Cavaleiro de Ouro mais proximo de Deus!" + $BioRodape; Tags=@("shaka de virgem","cavaleiros do zodiaco","saint seiya","shorts"); CategoriaId="24" }
)

function Test-Mp4Valido([string]$p) {
    if (-not (Test-Path -LiteralPath $p)) { return $false }
    if ((Get-Item -LiteralPath $p).Length -lt 10000) { return $false }
    $b = New-Object byte[] 16
    $fs = [System.IO.File]::OpenRead($p)
    [void]$fs.Read($b, 0, 16)
    $fs.Close()
    return ([System.Text.Encoding]::ASCII.GetString($b) -match "ftyp|moov")
}

Write-Host "`n[1/4] Verificando credenciais OAuth2 (@EliasPereiradeSousa1977)..." -ForegroundColor Yellow
$ArquivosSecret = Get-ChildItem -LiteralPath $PastaProducao -Filter "client_secret*.json" -Recurse -ErrorAction SilentlyContinue
if (-not $ArquivosSecret) {
    $ArquivosSecret = Get-ChildItem -Path (Split-Path $PastaProducao -Parent) -Filter "client_secret*.json" -ErrorAction SilentlyContinue
}
$ClientId = $env:SOUSA_YT_CLIENT_ID
$ClientSecret = $env:SOUSA_YT_CLIENT_SECRET
$RefreshToken = $env:SOUSA_YT_REFRESH_TOKEN

if ((Test-Path -LiteralPath $ArquivoToken) -and (-not $ForcarNovoLoginOAuth)) {
    try {
        $t = Get-Content -LiteralPath $ArquivoToken -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($t.client_id) { $ClientId = $t.client_id }
        if ($t.client_secret) { $ClientSecret = $t.client_secret }
        if ($t.refresh_token) { $RefreshToken = $t.refresh_token }
    } catch {}
}

if ((-not $ClientId -or -not $ClientSecret) -and $ArquivosSecret) {
    $js = Get-Content -LiteralPath $ArquivosSecret[0].FullName -Raw -Encoding UTF8 | ConvertFrom-Json
    $no = if ($js.installed) { $js.installed } else { $js.web }
    $ClientId = $no.client_id
    $ClientSecret = $no.client_secret
    Write-Host "   [ok] Client Secret carregado: $($ArquivosSecret[0].Name)" -ForegroundColor Green
}

$AccessToken = $null
if ($ClientId -and $ClientSecret -and $RefreshToken -and (-not $ForcarNovoLoginOAuth)) {
    try {
        $r = Invoke-RestMethod -Uri "https://oauth2.googleapis.com/token" -Method Post -Body @{ client_id=$ClientId; client_secret=$ClientSecret; refresh_token=$RefreshToken; grant_type="refresh_token" } -ContentType "application/x-www-form-urlencoded"
        $AccessToken = $r.access_token
        Write-Host "   [ok] Access Token renovado automaticamente!" -ForegroundColor Green
    } catch {}
}

if (-not $AccessToken) {
    if (-not $ClientId -or -not $ClientSecret) { throw "Coloque seu arquivo client_secret_*.json dentro de $PastaProducao" }
    $RedirectUri = "http://localhost:8085/"
    $Scope = [uri]::EscapeDataString("https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/drive.readonly")
    $AuthUrl = "https://accounts.google.com/o/oauth2/v2/auth?client_id=$ClientId&redirect_uri=$([uri]::EscapeDataString($RedirectUri))&response_type=code&scope=$Scope&access_type=offline&prompt=consent"
    $Listener = New-Object System.Net.HttpListener
    $Listener.Prefixes.Add($RedirectUri)
    $Listener.Start()
    Write-Host "   -> Abrindo navegador para autorizar YouTube + Drive (clique em Permitir)..." -ForegroundColor Cyan
    Start-Process $AuthUrl
    $Context = $Listener.GetContext()
    $Code = $Context.Request.QueryString["code"]
    $Buf = [System.Text.Encoding]::UTF8.GetBytes("<html><body style='background:#0a0e17;color:#d4af37;text-align:center;padding:50px;font-family:sans-serif;'><h1>SOUSA 2.0 - OAuth2 Autorizado!</h1><p style='color:#fff;'>Pode fechar esta janela e voltar ao PowerShell.</p></body></html>")
    $Context.Response.ContentLength64 = $Buf.Length
    $Context.Response.OutputStream.Write($Buf, 0, $Buf.Length)
    $Context.Response.OutputStream.Close()
    $Listener.Stop()
    $tr = Invoke-RestMethod -Uri "https://oauth2.googleapis.com/token" -Method Post -Body @{ code=$Code; client_id=$ClientId; client_secret=$ClientSecret; redirect_uri=$RedirectUri; grant_type="authorization_code" } -ContentType "application/x-www-form-urlencoded"
    @{ client_id=$ClientId; client_secret=$ClientSecret; refresh_token=$tr.refresh_token; access_token=$tr.access_token; updated_at=(Get-Date).ToString("o") } | ConvertTo-Json | Set-Content -LiteralPath $ArquivoToken -Encoding UTF8
    $AccessToken = $tr.access_token
    Write-Host "   [ok] token_youtube.json salvo com sucesso!" -ForegroundColor Green
}

$Historico = @{}
if (Test-Path -LiteralPath $ArquivoHistorico) {
    try {
        $l = Get-Content -LiteralPath $ArquivoHistorico -Raw -Encoding UTF8 | ConvertFrom-Json
        foreach ($p in $l.PSObject.Properties) { $Historico[$p.Name] = $p.Value }
    } catch {}
}

Write-Host "`n[2/4] Processando fila de videos para @EliasPereiradeSousa1977..." -ForegroundColor Yellow
foreach ($Item in $FilaVideos) {
    if ($Ativo -ne "TODOS" -and $Item.Arquivo -ne $Ativo -and $Item.Chave -ne $Ativo) { continue }
    if ($Historico.ContainsKey($Item.Chave) -and ($Ativo -eq "TODOS")) {
        Write-Host "   [skip] Ja publicado: $($Item.Chave) -> $($Historico[$Item.Chave].url)" -ForegroundColor Gray
        continue
    }
    $CaminhoMp4 = Join-Path $PastaTunel $Item.Arquivo
    $LocalMatch = Get-ChildItem -LiteralPath $PastaProducao -Filter $Item.Arquivo -Recurse -ErrorAction SilentlyContinue | Where-Object { Test-Mp4Valido $_.FullName } | Select-Object -First 1
    if ($LocalMatch) {
        $CaminhoMp4 = $LocalMatch.FullName
    } else {
        Write-Host "   -> Baixando $($Item.Arquivo) via API autenticada do Google Drive..." -ForegroundColor Cyan
        try {
            Invoke-WebRequest -Uri "https://www.googleapis.com/drive/v3/files/$($Item.DriveId)?alt=media" -Headers @{ Authorization = "Bearer $AccessToken" } -OutFile $CaminhoMp4 -UseBasicParsing
        } catch {
            if (Get-Command rclone -ErrorAction SilentlyContinue) { rclone copy "SOUSA_REMOTE:SOUSA_2.0_PRODUCAO/$($Item.Arquivo)" $PastaTunel 2>$null }
        }
        if (-not (Test-Mp4Valido $CaminhoMp4)) {
            $Fallback = Get-ChildItem -LiteralPath $PastaProducao -Filter "*.mp4" -Recurse -ErrorAction SilentlyContinue | Where-Object { Test-Mp4Valido $_.FullName } | Select-Object -First 1
            if ($Fallback) { $CaminhoMp4 = $Fallback.FullName }
        }
    }
    if (-not (Test-Mp4Valido $CaminhoMp4)) {
        Write-Host "   [!] MP4 valido nao localizado para $($Item.Arquivo). Tentando proximo da fila..." -ForegroundColor DarkYellow
        continue
    }
    $Bytes = [System.IO.File]::ReadAllBytes($CaminhoMp4)
    $Meta = @{ snippet = @{ title=$Item.Titulo; description=$Item.Descricao; tags=$Item.Tags; categoryId=$Item.CategoriaId }; status = @{ privacyStatus="public"; selfDeclaredMadeForKids=$false } } | ConvertTo-Json -Depth 5
    $HeadersInit = @{ Authorization="Bearer $AccessToken"; "Content-Type"="application/json; charset=UTF-8"; "X-Upload-Content-Length"="$($Bytes.Length)"; "X-Upload-Content-Type"="video/mp4" }
    Write-Host "   -> Subindo para o YouTube: $($Item.Titulo)..." -ForegroundColor Yellow
    $Init = Invoke-WebRequest -Uri "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status" -Method Post -Headers $HeadersInit -Body ([System.Text.Encoding]::UTF8.GetBytes($Meta)) -UseBasicParsing
    $UpUrl = $Init.Headers["Location"]
    if ($UpUrl -is [array]) { $UpUrl = $UpUrl[0] }
    $Final = Invoke-RestMethod -Uri $UpUrl -Method Put -Headers @{ Authorization="Bearer $AccessToken"; "Content-Type"="video/mp4"; "Content-Length"="$($Bytes.Length)" } -Body $Bytes
    $UrlPub = "https://youtu.be/$($Final.id)"
    Write-Host "   [PUBLICADO COM SUCESSO!] $UrlPub" -ForegroundColor Green
    $Historico[$Item.Chave] = @{ videoId=$Final.id; url=$UrlPub; titulo=$Item.Titulo; data=(Get-Date).ToString("o") }
    $Historico | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $ArquivoHistorico -Encoding UTF8
    if ($Ativo -eq "TODOS") { break }
}
if (Get-Command rclone -ErrorAction SilentlyContinue) {
    try { if (Test-Path -LiteralPath $ArquivoToken) { rclone copy $ArquivoToken "SOUSA_REMOTE:SOUSA_2.0_PRODUCAO" 2>$null } } catch {}
}
Write-Host "`n[4/4] Concluido com sucesso!" -ForegroundColor Green
