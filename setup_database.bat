@echo off
title Mizan Tech Institute - Database Setup
echo.
echo  =========================================
echo   Mizan Tech Institute - Sales ERP
echo   Database Setup Script
echo  =========================================
echo.

set PGPATH=C:\Program Files\PostgreSQL\16\bin
set ODOO_PATH=C:\Program Files\Odoo 16.0.20260717

echo [1/4] Creating database mizan_odoo...
"%PGPATH%\psql.exe" -U postgres -h localhost -p 5432 -c "CREATE DATABASE mizan_odoo OWNER openpg TEMPLATE template0 ENCODING 'UTF8';" postgres

echo [2/4] Setting permissions...
"%PGPATH%\psql.exe" -U postgres -h localhost -p 5432 -c "ALTER USER openpg SUPERUSER CREATEDB;" postgres
"%PGPATH%\psql.exe" -U postgres -h localhost -p 5432 -c "GRANT ALL PRIVILEGES ON SCHEMA public TO openpg;" mizan_odoo

echo [3/4] Initializing Odoo database...
"%ODOO_PATH%\python\python.exe" "%ODOO_PATH%\server\odoo-bin" ^
  --http-port=8087 ^
  --addons-path="%ODOO_PATH%\server\odoo\addons,C:\mizan-tech-erp\addons" ^
  --db_host=localhost --db_port=5432 ^
  --db_user=openpg --db_password=openpgpwd ^
  -d mizan_odoo -i base --without-demo=all --stop-after-init

echo [4/4] Setting up accounting...
"%PGPATH%\psql.exe" -U postgres -h localhost -p 5432 -d mizan_odoo -c "INSERT INTO account_journal (name, code, type, company_id, sequence, invoice_reference_type, invoice_reference_model, refund_sequence) VALUES ('Customer Invoices', 'INV', 'sale', 1, 1, 'none', 'odoo', false) ON CONFLICT DO NOTHING;"

echo.
echo  =========================================
echo   Setup Complete!
echo   Now run: start_mizan_odoo.bat
echo   Then open: http://localhost:8087
echo  =========================================
echo.
pause
