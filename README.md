# 🏫 Mizan Tech Institute — Sales ERP (Tiiseraleh)

> Built on **Odoo 16** | Port **8087** | Custom Sales ERP with AI Features

---

## 📋 Project Overview

This is a fully customized Sales ERP system built for **Mizan Tech Institute**, branded as **Tiiseraleh**.

| Item | Detail |
|---|---|
| **Platform** | Odoo 16 Community |
| **Port** | 8087 |
| **Database** | PostgreSQL |
| **Custom Module** | `mizan_sales` |
| **Client** | Ahmed / Mizan Tech Institute |

---

## 🚀 Features

### Sales Management
- Custom Sale Orders with Mizan Tech branding
- Branch classification (Main, Branch 1, Branch 2, Online)
- Sales category (Training, Consulting, Software, Support)
- Custom sequence: `MTI/SALE/2024/00001`
- Priority levels and internal notes

### 🤖 AI Features
- **AI Lead Scoring** — scores each lead 0–100
- **AI Grade** — ❄️ Cold / 🔥 Warm / ⚡ Hot
- **AI Recommendation** — next best action on each order
- **AI Next Action** — CRM lead follow-up suggestions
- One-click score computation (no external API needed — built-in logic)

### CRM Pipeline
- Lead scoring with grade badges
- Program interest tracking (Diploma, Short Course, Certification, etc.)
- Follow-up date tracking

### Customer Management
- Customer types (Individual, Corporate, Government, NGO)
- Student/Client ID
- Total purchase history
- Star rating

### Reports
- Branded PDF quotations/orders with Mizan Tech header
- Sales analysis dashboard
- Invoice tracking

### Security
- **Sales Manager**: Full access to all orders
- **Salesperson**: Can only see and edit their own orders

---

## 🛠 Installation

### Prerequisites
- Odoo 16 installed (not Docker)
- PostgreSQL running
- Python 3.10+

### Step 1: Configure the database

Open `config/odoo.conf` and update:

```ini
db_host = localhost
db_port = 5432
db_name = mizan_odoo
db_user = YOUR_POSTGRES_USER
db_password = YOUR_POSTGRES_PASSWORD
```

### Step 2: Set your Odoo addons path

In `config/odoo.conf`, update `addons_path` to include your Odoo installation path:

```ini
addons_path = C:\Program Files\Odoo 16\server\odoo\addons,D:\mizan-tech-erp\addons
```

> ⚠️ Adjust `C:\Program Files\Odoo 16` to match where Odoo 16 is installed on your machine.

### Step 3: Create the database

```bash
# Using psql or pgAdmin, create:
CREATE DATABASE mizan_odoo;
```

### Step 4: Start Odoo on port 8087

**Option A — Double-click** `start_mizan_odoo.bat`

**Option B — Command line:**
```bat
"C:\Program Files\Odoo 16\server\odoo-bin" -c "D:\mizan-tech-erp\config\odoo.conf"
```

### Step 5: Install the module

1. Open browser → `http://localhost:8087`
2. Create database (if first time): name it `mizan_odoo`, set master password `MizanTech@2024!`
3. Go to **Apps** → Click **Update Apps List**
4. Search for **Mizan Tech** → Click **Install**

---

## 📁 Project Structure

```
mizan-tech-erp/
├── config/
│   └── odoo.conf              ← Odoo config (port 8087)
├── addons/
│   └── mizan_sales/
│       ├── __manifest__.py    ← Module declaration
│       ├── __init__.py
│       ├── models/
│       │   ├── mizan_sale_order.py    ← Extended Sale Order + AI scoring
│       │   ├── mizan_crm_lead.py      ← Extended CRM Lead + AI grading
│       │   ├── mizan_customer.py      ← Extended Customer profile
│       │   └── mizan_dashboard.py     ← Dashboard data
│       ├── views/
│       │   ├── mizan_sale_views.xml   ← Sale order & customer views
│       │   ├── mizan_crm_views.xml    ← CRM views
│       │   ├── mizan_dashboard_views.xml
│       │   └── mizan_menu.xml         ← App menu
│       ├── reports/
│       │   ├── mizan_sale_report.xml          ← Report action
│       │   └── mizan_sale_report_template.xml ← PDF template
│       ├── security/
│       │   ├── ir.model.access.csv    ← Model permissions
│       │   └── mizan_security.xml     ← Row-level security rules
│       ├── data/
│       │   └── mizan_data.xml         ← Sequences & default data
│       ├── controllers/
│       │   └── main.py                ← JSON API endpoints
│       └── static/
│           ├── src/
│           │   ├── css/mizan_style.css
│           │   └── js/mizan_dashboard.js
│           └── description/
│               └── index.html
├── logs/                      ← Auto-created on first start
├── start_mizan_odoo.bat       ← One-click launcher
└── README.md
```

---

## 🔐 Default Credentials

| Field | Value |
|---|---|
| URL | `http://localhost:8087` |
| Master Password | `MizanTech@2024!` |
| Admin User | `admin` |
| Admin Password | Set during DB creation |

---

## 📤 Sending to Client (Ahmed)

1. Push this repo to GitHub (see below)
2. Ahmed clones the repo
3. Ahmed runs `start_mizan_odoo.bat`
4. Opens `http://localhost:8087`

---

## 🐙 Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Mizan Tech Institute Sales ERP - Tiiseraleh"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/mizan-tech-sales-erp.git
git push -u origin main
```

---

## 👨‍💻 Built for

**Client:** Ahmed  
**Organization:** Mizan Tech Institute  
**System Name:** Tiiseraleh Sales ERP  
**Platform:** Odoo 16, Port 8087
