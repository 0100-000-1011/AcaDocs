@echo off
title MAT1011 Wiki
rem Launcher for Windows - lives in the site root next to index.html
rem All paths are relative to this script's own directory.
cd /d "%~dp0"

if not exist "index.html" (
  echo [X] index.html not found in this folder.
  pause
  exit /b 1
)

rem Locate a working Python 3: prefer "py -3", then python, then python3
set "PY="
py -3 --version >nul 2>nul && set "PY=py -3" && goto run
python --version >nul 2>nul && set "PY=python" && goto run
python3 --version >nul 2>nul && set "PY=python3" && goto run

echo [X] Python 3 not found.
echo     Install it from https://www.python.org/downloads/
echo     and tick "Add python.exe to PATH" during setup.
pause
exit /b 1

:run
%PY% "launcher.py"
if errorlevel 1 pause
