@echo off
title Updating Mizan Sales Module...

echo.
echo  =========================================
echo   Updating mizan_sales module...
echo  =========================================
echo.

REM Kill any old Odoo process
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8087"') do taskkill /PID %%a /F 2>nul
timeout /t 2 /nobreak >nul

"C:\Program Files\Odoo 16.0.20260717\python\python.exe" ^
  "C:\Program Files\Odoo 16.0.20260717\server\odoo-bin" ^
  --http-port=8087 ^
  --addons-path="C:\Program Files\Odoo 16.0.20260717\server\odoo\addons,D:\mizan-tech-erp\addons" ^
  --db_host=localhost ^
  --db_port=5432 ^
  --db_user=openpg ^
  --db_password=openpgpwd ^
  -d mizan_odoo ^
  -u mizan_sales

pause
