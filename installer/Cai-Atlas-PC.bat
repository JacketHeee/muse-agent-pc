@echo off
chcp 65001 >nul
title Cai dat Atlas PC Agent
echo Dang mo trinh cai dat Atlas PC Agent...
echo Neu Windows hoi co cho phep chay khong, hay chon Run / Yes.
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1"
if errorlevel 1 (
  echo.
  echo Cai dat chua hoan tat. Hay doc thong bao loi o tren va lam theo huong dan.
  pause
)
