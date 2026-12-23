@echo off
title Website Index
rem Website index launcher (Windows) - lives in the Website root.
rem Starts the local index controller (8734) and opens the index page in browser.
rem All paths are relative to this script's own directory.
cd /d "%~dp0"

if not exist "index.html" (
  echo [X] index.html not found in this folder.
  pause
  exit /b 1
)
if not exist "_index_server.py" (
  echo [X] _index_server.py not found in this folder.
  pause
  exit /b 1
)

set "PY="
py -3 --version >nul 2>nul && set "PY=py -3" && goto run
python --version >nul 2>nul && set "PY=python" && goto run
python3 --version >nul 2>nul && set "PY=python3" && goto run

echo [X] Python 3 not found. Install from https://www.python.org/downloads/
pause
exit /b 1

:run
%PY% "_index_server.py"
if errorlevel 1 pause
