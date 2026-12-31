<#
.SYNOPSIS
    Provisionador Autônomo Oracle Cloud Always Free (4 OCPUs / 24GB RAM / 200GB Disk)
    Ecossistema: SOUSA 2.0 | Governança: Regra 0800 & Lei SSOT
    Fundador: Elias Pereira de Sousa
#>

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# ==============================================================================
# 1. PARÂMETROS DA CONTA ORACLE (PREENCHA APENAS ESTES 4 CAMPOS DO PAINEL OCI)
# ==============================================================================
$COMPARTMENT_ID      = "ocid1.tenancy.oc1..SEU_COMPARTMENT_OU_TENANCY_OCID"
$SUBNET_ID           = "ocid1.subnet.oc1..SUA_SUBNET_PUBLICA_OCID"
$IMAGE_ID            = "ocid1.image.oc1..SUA_IMAGEM_UBUNTU_ARM_OCID"
$AVAILABILITY_DOMAIN = "SEU-AD:SA-SAOPAULO-1-AD-1"

# ==============================================================================
# 2. TRAVA PÉTREA REGRA 0800 (NÃO ALTERAR — GARANTE CUSTO ZERO PERMANENTE)
# ==============================================================================
$VM_NAME       = "SOUSA-CONNECT-NO1-0800"
$SHAPE         = "VM.Standard.A1.Flex"
$OCPUS         = 4
$MEMORY_GB     = 24
$BOOT_SIZE_GB  = 200
$WAIT_SECONDS  = 60

$BASE_DIR      = $PSScriptRoot
$SSH_DIR       = "$env:USERPROFILE\.ssh"
$SSH_KEY_PUB   = "$SSH_DIR\sousa_oci_arm.pub"
$SSH_KEY_PRIV  = "$SSH_DIR\sousa_oci_arm"
$LOG_FILE      = Join-Path $BASE_DIR "logs_oci_provisioner.txt"

function Write-Log {
    param([string]$Msg, [string]$Color = "Cyan")
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $line = "[$timestamp] $Msg"
    Write-Host $line -ForegroundColor $Color
    Add-Content -Path $LOG_FILE -Value $line
}

Write-Host "=================================================================" -ForegroundColor Yellow
Write-Host "  SOUSA 2.0 - MOTOR DE PROVISIONAMENTO ORACLE ALWAYS FREE (0800) " -ForegroundColor Yellow
Write-Host "=================================================================" -ForegroundColor Yellow

# ETAPA 1: INSTALAÇÃO AUTOMÁTICA DO OCI CLI VIA WINGET
if (-not (Get-Command "oci" -ErrorAction SilentlyContinue)) {
    Write-Log "OCI CLI não encontrado. Iniciando instalação silenciosa via winget..." "Yellow"
    winget install --id Oracle.OCICLI -e --source winget --accept-package-agreements --accept-source-agreements
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    if (-not (Get-Command "oci" -ErrorAction SilentlyContinue)) {
        Write-Log "OCI CLI instalado, mas requer reinício do terminal. Feche e abra o PowerShell novamente." "Red"
        exit 1
    }
    Write-Log "OCI CLI instalado com sucesso!" "Green"
} else {
    Write-Log "OCI CLI já está instalado no sistema." "Green"
}

# ETAPA 2: VERIFICAÇÃO DE CONFIGURAÇÃO API E GERAÇÃO DE CHAVE SSH
$OCI_CONFIG = "$env:USERPROFILE\.oci\config"
if (-not (Test-Path $OCI_CONFIG)) {
    Write-Log "Arquivo de credenciais não encontrado em $OCI_CONFIG. Iniciando assistente..." "Yellow"
    oci setup config
}

if (-not (Test-Path $SSH_KEY_PUB)) {
    Write-Log "Gerando par de chaves SSH exclusivo para o servidor SOUSA Connect..." "Cyan"
    if (-not (Test-Path $SSH_DIR)) { New-Item -ItemType Directory -Path $SSH_DIR | Out-Null }
    ssh-keygen -t ed25519 -f $SSH_KEY_PRIV -N '""' -C "sousa2.0-oracle-0800" | Out-Null
    Write-Log "Chave SSH salva em: $SSH_KEY_PRIV" "Green"
}

if ($COMPARTMENT_ID -like "*SEU_COMPARTMENT*") {
    Write-Log "OCI CLI e Chave SSH prontos! Falta apenas preencher os 4 OCIDs no topo do script." "Yellow"
    exit 0
}

# ETAPA 3: LOOP AUTOMÁTICO ANTI-OUT-OF-CAPACITY (24GB RAM / 200GB DISK)
$ShapeConfigJson = "{`"ocpus`": $OCPUS, `"memoryInGBs`": $MEMORY_GB}"
$Attempt = 1

Write-Log "Iniciando ciclo de captura de vaga ARM ($OCPUS OCPUs | ${MEMORY_GB}GB RAM | ${BOOT_SIZE_GB}GB Disco)..." "Cyan"

while ($true) {
    Write-Log "Tentativa #$Attempt - Solicitando instância $VM_NAME na Oracle Cloud..." "White"
    $ErrorActionPreference = "Continue"
    $Result = oci compute instance launch `
        --availability-domain $AVAILABILITY_DOMAIN `
        --compartment-id $COMPARTMENT_ID `
        --shape $SHAPE `
        --shape-config $ShapeConfigJson `
        --display-name $VM_NAME `
        --image-id $IMAGE_ID `
        --subnet-id $SUBNET_ID `
        --assign-public-ip true `
        --boot-volume-size-in-gbs $BOOT_SIZE_GB `
        --ssh-authorized-keys-file $SSH_KEY_PUB `
        --output json 2>&1

    if ($LASTEXITCODE -eq 0) {
        $InstanceData = $Result | ConvertFrom-Json
        $InstanceId = $InstanceData.data.id
        Write-Log "SUCESSO ABSOLUTO! Máquina criada com OCID: $InstanceId" "Green"
        Start-Sleep -Seconds 30
        $VnicJson = oci compute instance list-vnics --instance-id $InstanceId --output json | ConvertFrom-Json
        $PublicIp = $VnicJson.data[0].'public-ip'
        Write-Host "IP Público : $PublicIp" -ForegroundColor White
        Write-Host "Acesso SSH : ssh -i `"$SSH_KEY_PRIV`" ubuntu@$PublicIp" -ForegroundColor Cyan
        break
    } else {
        $ErrorText = $Result | Out-String
        if ($ErrorText -match "Out of host capacity" -or $ErrorText -match "InternalError" -or $ErrorText -match "TooManyRequests") {
            Write-Log "Sem capacidade ARM disponível neste momento. Nova tentativa em ${WAIT_SECONDS}s..." "Yellow"
        } else {
            Write-Log "Erro de parâmetro detectado:" "Red"
            Write-Host $ErrorText -ForegroundColor DarkRed
            break
        }
    }
    $Attempt++
    Start-Sleep -Seconds $WAIT_SECONDS
}
