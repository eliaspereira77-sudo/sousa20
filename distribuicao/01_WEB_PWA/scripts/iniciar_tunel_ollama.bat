@echo off
REM SOUSA 2.0 - Script de Inicializa??o do T?nel Reverso
REM Conecta o Desktop ? nuvem GCP, expondo Ollama e Frellmalpi

echo ================================================================================
echo   SOUSA 2.0: INICIANDO T?NEL REVERSO PARA NUVEM
echo ================================================================================
echo.

REM Configura??es
set GCP_USER=Dionisio Lima
set GCP_HOST=sousa-computer
set PORTA_OLLAMA_LOCAL=11434
set PORTA_OLLAMA_REMOTA=11434
set PORTA_FRELLMALPI_LOCAL=8080
set PORTA_FRELLMALPI_REMOTA=8080

echo [1/3] Verificando Ollama local...
curl -s http://localhost:%PORTA_OLLAMA_LOCAL%/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo   ?? Ollama n?o est? respondendo. Iniciando...
    start /b ollama serve
    timeout /t 3 /nobreak >nul
)
echo   ? Ollama pronto.

echo [2/3] Estabelecendo t?nel SSH reverso...
echo   ? Ollama: localhost:%PORTA_OLLAMA_LOCAL% ? nuvem:%PORTA_OLLAMA_REMOTA%
echo   ? Frellmalpi: localhost:%PORTA_FRELLMALPI_LOCAL% ? nuvem:%PORTA_FRELLMALPI_REMOTA%
echo.

REM T?nel SSH reverso com reconex?o autom?tica
ssh -N -R %PORTA_OLLAMA_REMOTA%:localhost:%PORTA_OLLAMA_LOCAL% ^
      -R %PORTA_FRELLMALPI_REMOTA%:localhost:%PORTA_FRELLMALPI_LOCAL% ^
      -o ServerAliveInterval=60 ^
      -o ServerAliveCountMax=3 ^
      -o ExitOnForwardFailure=yes ^
      %GCP_USER%@%GCP_HOST%

echo.
echo   ? T?nel encerrado. Verifique a conex?o com a nuvem.
pause
