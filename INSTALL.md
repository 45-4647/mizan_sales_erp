# Mizan Tech Institute - Sales ERP
## Installation Guide for Client (Ahmed)

---

## Requirements

Install these before anything else:

| Software | Version | Download |
|---|---|---|
| **Odoo** | 16.0 | https://www.odoo.com/download |
| **PostgreSQL** | 14 or higher | https://www.postgresql.org/download/windows |
| **Git** | latest | https://git-scm.com/download/win |
| **Google Chrome** | latest | https://www.google.com/chrome |

---

## Step 1 — Install Odoo 16

1. Go to https://www.odoo.com/download
2. Select **Version 16.0** → **Windows**
3. Download and run the installer
4. During install:
   - Port: leave as `8069` (we will change later)
   - PostgreSQL password: remember this password
5. Finish installation

---

## Step 2 — Install PostgreSQL

> Skip this if PostgreSQL was installed with Odoo

1. Download from https://www.postgresql.org/download/windows
2. Run installer
3. Set password for `postgres` user — **remember this password**
4. Default port: `5432` — leave as is
5. Finish installation

---

## Step 3 — Clone the Project

Open **PowerShell** and run:

```powershell
git clone https://github.com/YOUR_USERNAME/mizan-tech-sales-erp.git C:\mizan-tech-erp
```

---

## Step 4 — Create the Database

Open **PowerShell as Administrator** and run:

```powershell
# Create database
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -p 5432 -c "CREATE DATABASE mizan_odoo OWNER openpg TEMPLATE template0 ENCODING 'UTF8';" postgres

# Give openpg full permissions
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -p 5432 -c "ALTER USER openpg SUPERUSER CREATEDB;" postgres
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -p 5432 -c "GRANT ALL PRIVILEGES ON SCHEMA public TO openpg;" mizan_odoo
```

> Replace `PostgreSQL\16` with your PostgreSQL version folder name

---

## Step 5 — Configure odoo.conf

Open `C:\mizan-tech-erp\config\odoo.conf.example`

Copy it and rename to `odoo.conf` in the same folder.

Edit these lines to match your system:

```ini
addons_path = C:\Program Files\Odoo 16.0.XXXXXXXX\server\odoo\addons,C:\mizan-tech-erp\addons
db_user = openpg
db_password = openpgpwd
```

> Replace `Odoo 16.0.XXXXXXXX` with the exact folder name in your `C:\Program Files\`

---

## Step 6 — Start Odoo

Open **PowerShell as Administrator** and run:

```powershell
& "C:\Program Files\Odoo 16.0.XXXXXXXX\python\python.exe" "C:\Program Files\Odoo 16.0.XXXXXXXX\server\odoo-bin" --http-port=8087 --addons-path="C:\Program Files\Odoo 16.0.XXXXXXXX\server\odoo\addons,C:\mizan-tech-erp\addons" --db_host=localhost --db_port=5432 --db_user=openpg --db_password=openpgpwd -d mizan_odoo -i base --without-demo=all
```

> Replace `Odoo 16.0.XXXXXXXX` with your exact Odoo folder name

Wait 3-5 minutes until you see:
```
HTTP service (werkzeug) running on ...:8087
```

---

## Step 7 — Open Browser

Go to: **http://localhost:8087**

Login:
- Email: `admin`
- Password: `admin`

---

## Step 8 — Install Mizan Sales Module

1. Click **Apps** in top menu
2. Click **Update Apps List** → confirm
3. Remove the `Apps` filter
4. Search: `Mizan Tech`
5. Click **Install**
6. Wait 2 minutes

---

## Step 9 — Set Up Accounting

1. Go to **Apps** → search `Ethiopia Accounting` → **Activate**
2. Run these in Admin PowerShell (replace password with your postgres password):

```powershell
# Create Sales Journal
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -p 5432 -d mizan_odoo -c "INSERT INTO account_journal (name, code, type, company_id, sequence, invoice_reference_type, invoice_reference_model, refund_sequence) VALUES ('Customer Invoices', 'INV', 'sale', 1, 1, 'none', 'odoo', false) ON CONFLICT DO NOTHING;"

# Set Income Account on products
& "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -h localhost -p 5432 -d mizan_odoo -c "INSERT INTO ir_property (name, fields_id, company_id, res_id, type, value_reference) SELECT 'property_account_income_id', f.id, 1, CONCAT('product.category,', c.id), 'many2one', 'account.account,' || a.id FROM ir_model_fields f, product_category c, account_account a WHERE f.name = 'property_account_income_id' AND f.model = 'product.template' AND c.name = 'All' AND a.code = '110000' ON CONFLICT DO NOTHING;"
```

---

## Step 10 — Set Up Company

1. Go to **Settings → General Settings**
2. Set **Company Name**: `Mizan Tech Institute`
3. Set **Currency**: `ETB - Ethiopian Birr`
4. Upload company logo
5. Click **Save**

---

## Daily Use — Start the System

Every time you want to use the system, open **PowerShell as Administrator** and run:

```powershell
& "C:\Program Files\Odoo 16.0.XXXXXXXX\python\python.exe" "C:\Program Files\Odoo 16.0.XXXXXXXX\server\odoo-bin" --http-port=8087 --addons-path="C:\Program Files\Odoo 16.0.XXXXXXXX\server\odoo\addons,C:\mizan-tech-erp\addons" --db_host=localhost --db_port=5432 --db_user=openpg --db_password=openpgpwd -d mizan_odoo
```

Then open: **http://localhost:8087**

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `Site not reached` | Odoo is not running — run the start command |
| `Internal Server Error` | Check log: `Get-Content "C:\Program Files\Odoo 16.0.XXXXXXXX\server\odoo.log" -Tail 20` |
| `No journal found` | Run Step 9 accounting commands again |
| `Missing account` | Run Step 9 accounting commands again |
| Port 8087 already in use | Run: `netstat -ano \| findstr ":8087"` then kill that process |
