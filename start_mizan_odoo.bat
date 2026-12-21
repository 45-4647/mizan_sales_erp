@echo off
REM ══════════════════════════════════════════════
REM  Mizan Tech Institute - Sales ERP Launcher
REM  Tiiseraleh | Odoo 16 | Port 8087
REM ══════════════════════════════════════════════

echo.
echo  =========================================
echo   Mizan Tech Institute - Sales ERP
echo   Tiiseraleh - Odoo 16
echo   Starting on port 8087...
echo  =========================================
echo.

REM Update this path to match your Odoo 16 installation
set ODOO_BIN=C:\Program Files\Odoo 16\server\odoo-bin
set ODOO_CONF=D:\mizan-tech-erp\config\odoo.conf

REM Create logs directory if not exists
if not exist "D:\mizan-tech-erp\logs" mkdir "D:\mizan-tech-erp\logs"

"%ODOO_BIN%" -c "%ODOO_CONF%"

pause
