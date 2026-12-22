@echo off
title Mizan Tech Institute - Sales ERP (Port 8087)

echo.
echo  =========================================
echo   Mizan Tech Institute - Sales ERP
echo   Mizan Institute - Odoo 16 - Port 8087
echo  =========================================
echo.

REM Kill any old Odoo process on port 8087
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8087"') do taskkill /PID %%a /F 2>nul

REM Create folders if missing
if not exist "D:\mizan-tech-erp\logs"     mkdir "D:\mizan-tech-erp\logs"
if not exist "D:\mizan-tech-erp\sessions" mkdir "D:\mizan-tech-erp\sessions"

echo Starting Odoo 16 on http://localhost:8087 ...
echo.

"C:\Program Files\Odoo 16.0.20260717\python\python.exe" ^
  "C:\Program Files\Odoo 16.0.20260717\server\odoo-bin" ^
  --http-port=8087 ^
  --addons-path="C:\Program Files\Odoo 16.0.20260717\server\odoo\addons,D:\mizan-tech-erp\addons" ^
  --db_host=localhost ^
  --db_port=5432 ^
  --db_user=openpg ^
  --db_password=openpgpwd ^
  -d mizan_odoo

pause
