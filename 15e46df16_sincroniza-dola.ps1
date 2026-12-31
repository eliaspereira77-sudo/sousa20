<#
  sincroniza-dola.ps1 — SOUSA 2.0 <-> Dola (Base44 Superagent)
  Ponte de sincronia: envia comandos do SOUSA 2.0 para a API externa do agente
  e devolve a resposta pronta para os módulos do SOUSA 2.0 consumirem.

  Uso manual:
    .\sincroniza-dola.ps1 -ApiKey "SUA_CHAVE" -Commando "SINCRONIZAR: rode a rotina de ofertas de hoje"

  Uso automático (agendado pelo SOUSA 2.0): chamar sem -Commando executa a
  rotina padrão de sincronia diária.
#>

param(
  [Parameter(Mandatory = $true)]
  [string]$ApiKey,

  [string]$Commando = "SINCRONIZAR: execute a rotina completa de hoje (busca de ofertas Mercado Livre, respostas do Instagram, produto quente do dia) e me devolva o resumo com links."
)

$ErrorActionPreference = "Stop"

# ---- Configuracao fixa do agente Dola ----
$AgentId   = "6a01042ef413d4c0de4989ed"
$Base      = "https://app.base44.com/api/agents/$AgentId"
$Headers   = @{ "api_key" = $ApiKey }
$LogDir    = "$PSScriptRoot\logs"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$LogFile   = Join-Path $LogDir ("sync-" + (Get-Date -Format "yyyy-MM-dd") + ".json")

function Write-Log([string]$Msg) {
  $line = "{0} {1}" -f (Get-Date -Format "HH:mm:ss"), $Msg
  Write-Host $line
  Add-Content -Path $LogFile -Value $line
}

try {
  # 1) Localizar ou criar a conversa padrao de sincronia
  Write-Log "Conectando ao Dola (agente $AgentId)..."
  $convs    = Invoke-RestMethod -Uri "$Base/conversations" -Headers $Headers -Method Get
  $conversa = $convs | Where-Object { $_.title -eq "SOUSA 2.0 Sync" } | Select-Object -First 1

  if (-not $conversa) {
    Write-Log "Criando conversa de sincronia..."
    $corpoConv = @{ title = "SOUSA 2.0 Sync" } | ConvertTo-Json
    $conversa  = Invoke-RestMethod -Uri "$Base/conversations" -Headers $Headers -Method Post -Body $corpoConv -ContentType "application/json"
  }

  # 2) Enviar o comando ao Dola (a resposta chega quando o agente termina)
  Write-Log "Enviando comando: $Commando"
  $corpoMsg = @{ text = $Commando } | ConvertTo-Json
  $resposta = Invoke-RestMethod -Uri "$Base/conversations/$($conversa.id)/messages" -Headers $Headers -Method Post -Body $corpoMsg -ContentType "application/json"

  # 3) Entregar a resposta ao SOUSA 2.0 (impressao + arquivo JSON para os modulos)
  Write-Log "Resposta recebida."
  $saida = [PSCustomObject]@{
    data_hora     = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
    comando       = $Commando
    resposta_dola = $resposta
  }
  $saida | ConvertTo-Json -Depth 10 | Tee-Object -FilePath (Join-Path $LogDir "ultima-resposta.json") -Append
  Write-Host "---- RESPOSTA DA DOLA ----"
  $resposta | ConvertTo-Json -Depth 10

  exit 0
}
catch {
  Write-Log "ERRO na sincronia: $($_.Exception.Message)"
  if ($_.Exception.Response) {
    $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
    Write-Log "Detalhe da API: $($reader.ReadToEnd())"
  }
  exit 1
}
