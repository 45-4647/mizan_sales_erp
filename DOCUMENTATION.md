# Mizan Tech Institute — Sales ERP
## Complete Developer & User Documentation

---

## 1. What Is This Module?

`mizan_sales` is a custom Odoo 16 addon built **on top of** the standard Odoo Sales module.
It does NOT replace Odoo Sales — it **inherits and extends** it.

### How Inheritance Works in Odoo

```
Odoo Core Modules          Our Custom Module
─────────────────          ─────────────────
sale_management    ◄───    mizan_sales inherits sale.order
crm                ◄───    mizan_sales inherits crm.lead
account            ◄───    mizan_sales inherits account.move
stock              ◄───    mizan_sales inherits stock.picking
res.partner        ◄───    mizan_sales inherits res.partner
```

When we write `_inherit = 'sale.order'` in Python, we get ALL fields and
methods from the standard sale.order model, then ADD our custom fields on top.

---

## 2. What This Module Inherits from Each Odoo Module

### From `sale_management` (Sales Module)
| Inherited Feature | What We Added |
|---|---|
| sale.order model | institute_branch, sales_category, ai_lead_score, ai_recommendation, priority_level, mizan_reference |
| Quotation form view | New "Mizan Tech Info" tab with AI score button |
| Sale order list view | Branch and category columns |
| Sale order sequence | Custom MTI/SALE/YEAR/##### sequence |
| PDF report | Branded Mizan Tech header on quotations/orders |

### From `crm` (CRM Module)
| Inherited Feature | What We Added |
|---|---|
| crm.lead model | ai_score, ai_grade, ai_next_action, institute_program, follow_up_date |
| Lead form view | New "AI Scoring" tab with score button |
| Opportunities pipeline | AI grade badge (Hot/Warm/Cold) |

### From `account` (Accounting Module)
| Inherited Feature | What We Added |
|---|---|
| Invoices | Accessible from Mizan menu |
| Payments | Accessible from Mizan menu |

### From `stock` (Inventory Module)
| Inherited Feature | What We Added |
|---|---|
| Deliveries | Accessible from Mizan menu |
| Products | Accessible from Mizan menu |

### From `base` (res.partner — Contacts)
| Inherited Feature | What We Added |
|---|---|
| res.partner model | customer_type, enrollment_date, student_id, total_purchases, customer_rating, notes_mizan |
| Contact form | New "Mizan Profile" tab |

---

## 3. Project File Structure & What Each File Does

```
D:\mizan-tech-erp\
│
├── config\
│   └── odoo.conf              ← Odoo server config (port, DB, addons path)
│
├── addons\
│   └── mizan_sales\           ← Our custom module folder
│       │
│       ├── __manifest__.py    ← Module declaration (name, version, dependencies, files list)
│       ├── __init__.py        ← Loads models and controllers Python packages
│       │
│       ├── models\            ← Python business logic
│       │   ├── __init__.py    ← Imports all model files
│       │   ├── mizan_sale_order.py   ← Extends sale.order (AI scoring, branch, category)
│       │   ├── mizan_crm_lead.py     ← Extends crm.lead (AI grade, program interest)
│       │   ├── mizan_customer.py     ← Extends res.partner (student profile)
│       │   └── mizan_dashboard.py    ← Dashboard data model (revenue, leads, quotes)
│       │
│       ├── views\             ← XML UI definitions
│       │   ├── mizan_sale_views.xml      ← Adds Mizan tab to Sale Order + Customer forms
│       │   ├── mizan_crm_views.xml       ← Adds AI Scoring tab to CRM Lead form
│       │   ├── mizan_dashboard_views.xml ← Dashboard client action definition
│       │   └── mizan_menu.xml            ← Main app menu (hides default Sales/CRM menus)
│       │
│       ├── reports\           ← PDF report templates
│       │   ├── mizan_sale_report.xml          ← Report action (registers the PDF report)
│       │   └── mizan_sale_report_template.xml ← HTML/QWeb template for the PDF
│       │
│       ├── security\          ← Access control
│       │   ├── ir.model.access.csv   ← CRUD permissions per model per group
│       │   └── mizan_security.xml    ← Row-level rules (salesperson sees own orders only)
│       │
│       ├── data\              ← Initial data loaded on install
│       │   └── mizan_data.xml        ← Sale order sequence + default sales team
│       │
│       ├── controllers\       ← HTTP/JSON API endpoints
│       │   ├── __init__.py
│       │   └── main.py        ← /mizan/dashboard/data endpoint (returns JSON metrics)
│       │
│       └── static\            ← Frontend assets
│           ├── src\
│           │   ├── css\mizan_style.css        ← Custom colors, card styles, branding
│           │   ├── js\mizan_dashboard.js      ← OWL dashboard component (fetches + renders data)
│           │   └── xml\mizan_dashboard.xml    ← OWL HTML template for the dashboard
│           └── description\
│               └── index.html  ← Module description shown in Odoo Apps list
│
├── logs\                      ← Odoo log files (auto-created)
├── sessions\                  ← Odoo session files (auto-created)
├── start_mizan_odoo.bat       ← Start Odoo on port 8087
├── update_mizan_module.bat    ← Restart + update mizan_sales module
├── README.md                  ← Quick start guide
└── DOCUMENTATION.md           ← This file
```

---

## 4. How to Start the System

### Every time you want to run Mizan ERP:

Open **Admin PowerShell** and run:
```powershell
& "C:\Program Files\Odoo 16.0.20260717\python\python.exe" "C:\Program Files\Odoo 16.0.20260717\server\odoo-bin" --http-port=8087 --addons-path="C:\Program Files\Odoo 16.0.20260717\server\odoo\addons,D:\mizan-tech-erp\addons" --db_host=localhost --db_port=5432 --db_user=openpg --db_password=openpgpwd -d mizan_odoo
```

Then open: **http://localhost:8087**
Login: **admin / admin**

### After changing any code (update module):
Add `-u mizan_sales` to the command:
```powershell
& "C:\Program Files\Odoo 16.0.20260717\python\python.exe" "C:\Program Files\Odoo 16.0.20260717\server\odoo-bin" --http-port=8087 --addons-path="C:\Program Files\Odoo 16.0.20260717\server\odoo\addons,D:\mizan-tech-erp\addons" --db_host=localhost --db_port=5432 --db_user=openpg --db_password=openpgpwd -d mizan_odoo -u mizan_sales
```

---

## 5. How the Client (Ahmed) Uses the Module

### Daily Workflow

#### Morning — Check Dashboard
1. Open http://localhost:8087
2. Click **📊 Dashboard**
3. Check: revenue this month, hot leads, pending quotes

#### Creating a Sale

**Step 1 — New Quotation**
- Go to **💼 Sales → Quotations → New**
- Select Customer
- Select Branch (Main/Branch1/Branch2/Online)
- Select Category (Training/Consulting/etc.)
- Add products with prices
- Click **🤖 Compute AI Score** → system rates the deal
- Click **Send by Email** to send to customer

**Step 2 — Confirm Order**
- When customer agrees → click **Confirm**
- Order number assigned (MTI/SALE/2024/00001)

**Step 3 — Create Invoice**
- Click **Create Invoice** button on the confirmed order
- Click **Confirm** on the invoice
- Click **Send & Print** to email invoice to customer

**Step 4 — Register Payment**
- When customer pays → open invoice
- Click **Register Payment**
- Select payment method (Cash/Bank)
- Enter amount → **Validate**
- Invoice shows ✅ Paid

#### Managing Leads (CRM)

**Step 1 — New Lead**
- Go to **🎯 CRM Pipeline → Leads → New**
- Enter contact name, phone, email
- Select Program Interest
- Set Expected Revenue
- Set Probability %

**Step 2 — Score the Lead**
- Click **🤖 AI Scoring tab**
- Click **Score This Lead**
- System shows: ❄️ Cold / 🔥 Warm / ⚡ Hot
- Read the AI Next Action suggestion

**Step 3 — Move Through Pipeline**
- Drag the lead card through stages in Kanban view:
  New → Qualified → Proposal → Won ✅

---

## 6. Key Custom Fields Reference

### On Sale Orders (mizan_sale_order.py)
| Field | Type | Purpose |
|---|---|---|
| mizan_reference | Char | Auto sequence MTI/SALE/YEAR/##### |
| institute_branch | Selection | Which campus this sale is for |
| sales_category | Selection | Type of product/service sold |
| ai_lead_score | Integer | 0-100 AI-calculated score |
| ai_recommendation | Text | AI-generated action advice |
| priority_level | Selection | Normal/High/Very High/Critical |

### On CRM Leads (mizan_crm_lead.py)
| Field | Type | Purpose |
|---|---|---|
| ai_score | Integer | 0-100 lead quality score |
| ai_grade | Selection | Cold/Warm/Hot computed from score |
| ai_next_action | Text | AI suggested next step |
| institute_program | Selection | Program the lead is interested in |
| follow_up_date | Date | When to contact next |

### On Customers (mizan_customer.py)
| Field | Type | Purpose |
|---|---|---|
| customer_type | Selection | Individual/Corporate/Government/NGO |
| student_id | Char | Unique student or client ID |
| enrollment_date | Date | First enrollment at Mizan Tech |
| total_purchases | Float | Sum of all confirmed orders (auto) |
| customer_rating | Selection | 1-5 star rating |

---

## 7. AI Scoring Logic

The AI scoring is **rule-based** (no external API needed):

### Sale Order Score
```
Order amount >= 10,000  → +40 points
Order amount >= 5,000   → +25 points
Order amount >= 1,000   → +15 points

Past orders >= 5        → +30 points
Past orders >= 2        → +20 points
Past orders >= 1        → +10 points

Category = Training     → +20 points
Category = Consulting   → +15 points
Other category          → +10 points

Maximum score = 100
```

### CRM Lead Score
```
Expected revenue >= 10,000  → +30 points
Expected revenue >= 3,000   → +20 points
Expected revenue >= 500     → +10 points

Probability × 0.4           → up to +40 points
Activity count × 5          → up to +20 points

Score >= 60 → ⚡ Hot
Score >= 25 → 🔥 Warm
Score < 25  → ❄️ Cold
```

---

## 8. Security Rules

| Group | Permissions |
|---|---|
| **Sales Manager** | See ALL orders from ALL salespersons |
| **Salesperson** | See ONLY their own orders |
| **Admin** | Full access to everything |

---

## 9. How to Push to GitHub

```bash
cd D:\mizan-tech-erp
git add .
git commit -m "update: Mizan Institute Sales ERP"
git push origin main
```

---

## 10. How Ahmed (Client) Gets the System

1. Ahmed clones the repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/mizan-tech-sales-erp.git
   ```
2. Installs Odoo 16 + PostgreSQL
3. Copies `config/odoo.conf.example` → `config/odoo.conf` and fills DB password
4. Runs the start command
5. Opens http://localhost:8087
6. Goes to Apps → Installs **Mizan Tech Sales ERP**
