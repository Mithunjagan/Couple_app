@echo off
setlocal
cd /d "%~dp0..\.."
if not exist "build\kaggle-env\Scripts\python.exe" (
  echo Run this file from the original couple-app workspace.
  pause
  exit /b 1
)
"build\kaggle-env\Scripts\python.exe" -u "build\mochi-v2\recover_v23.py"
echo For progress see share\Mochi-Training-v2\voice-recovered\STATUS.txt
pause
