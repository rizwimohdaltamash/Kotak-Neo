@echo off
echo ============================================================
echo  Starting Mock API Server and Trading Terminal
echo ============================================================
echo.
echo [1/2] Starting Mock API Server in background...
start "Mock API Server" cmd /k "python mock_api_server.py"
timeout /t 3 /nobreak >nul

echo [2/2] Starting Trading Terminal...
echo.
python main.py

echo.
echo Trading terminal closed.
pause
