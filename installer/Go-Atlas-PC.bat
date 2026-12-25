@echo off
chcp 65001 >nul
title Go cai dat Atlas PC Agent
echo Dang mo trinh go cai dat Atlas PC Agent...
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0uninstall.ps1"
if errorlevel 1 (
  echo.
  echo Go cai dat chua hoan tat. Hay doc thong bao o tren.
  pause
)
