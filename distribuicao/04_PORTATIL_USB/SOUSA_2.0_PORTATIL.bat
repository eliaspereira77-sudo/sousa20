@echo off
title SOUSA 2.0 - Modo Portatil
color 0A
echo ========================================================
echo    INICIANDO SOUSA 2.0 - MODO PORTATIL (USB)
echo    Holding Familiar Sousa
echo ========================================================
echo.
echo [1/2] Iniciando servidor local soberano...
start "" python -m http.server 8080 --directory frontend
timeout /t 2 /nobreak >nul
echo [2/2] Abrindo interface no navegador padrao...
start http://localhost:8080/splash.html
echo.
echo  SISTEMA ATIVO. Nao feche esta janela.
echo  Para encerrar, pressione CTRL+C e feche o navegador.
pause
