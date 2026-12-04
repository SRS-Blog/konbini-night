@echo off
cd /d "%~dp0"
start "konbini-viewer" /min cmd /c "python -m http.server 8899"
timeout /t 2 >nul
start "" http://127.0.0.1:8899/index.html
