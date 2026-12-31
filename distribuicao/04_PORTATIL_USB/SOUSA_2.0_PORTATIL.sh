#!/bin/bash
echo "========================================================"
echo "   INICIANDO SOUSA 2.0 - MODO PORTATIL (USB/Linux)"
echo "   Holding Familiar Sousa"
echo "========================================================"
echo ""
echo "[1/2] Iniciando servidor local soberano..."
python3 -m http.server 8080 --directory frontend &
SERVER_PID=$!
sleep 2
echo "[2/2] Abrindo interface no navegador..."
xdg-open http://localhost:8080/splash.html 2>/dev/null || echo "Abra manualmente: http://localhost:8080/splash.html"
echo ""
echo " SISTEMA ATIVO (PID: $SERVER_PID)."
echo " Para encerrar, pressione CTRL+C."
wait $SERVER_PID
