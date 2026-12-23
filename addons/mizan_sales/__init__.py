# -*- coding: utf-8 -*-
# ============================================================
# __init__.py — PYTHON PACKAGE ENTRY POINT
# ============================================================
# Every Python package needs an __init__.py file.
# In Odoo, this file tells Python WHICH sub-packages to load.
#
# When Odoo starts and loads this module, it runs this file.
# This file imports the 'models' and 'controllers' packages,
# which causes Python to run THEIR __init__.py files too,
# which in turn imports all the model/controller files.
#
# Flow:
#   Odoo loads mizan_sales
#       → runs mizan_sales/__init__.py  (this file)
#           → imports models package
#               → runs models/__init__.py
#                   → imports mizan_sale_order.py
#                   → imports mizan_crm_lead.py
#                   → imports mizan_customer.py
#                   → imports mizan_dashboard.py
#           → imports controllers package
#               → runs controllers/__init__.py
#                   → imports main.py
# ============================================================

from . import models
# The dot (.) means "from the current package"
# This imports the 'models' folder as a Python package
# Python will look for models/__init__.py and run it

from . import controllers
# This imports the 'controllers' folder as a Python package
# Python will look for controllers/__init__.py and run it
