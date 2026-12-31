@echo off
title PORTARIA EFEMERA - DESCONECTAR CREDENCIAL GOOGLE (SOUSA_GUARDIAN)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$cfg = (rclone config file | Select-Object -Last 1).Trim(); if (Test-Path $cfg) { Remove-Item $cfg -Force; Write-Host '[PORTARIA EFEMERA] Credenciais Google removidas deste PC. Nenhuma acao do Produtor ou Vigia pode rodar.' -ForegroundColor Green } else { Write-Host 'Nenhuma credencial ativa neste PC.' -ForegroundColor Yellow }"
pause
