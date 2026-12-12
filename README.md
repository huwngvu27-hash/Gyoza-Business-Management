# 🥟 Gyoza House – POS & Business Management System

A lightweight Point-of-Sale (POS), inventory control, and financial analytics system built to support real-world Gyoza retail operations, replacing manual order tracking and profit/loss calculations.

---

## 🎯 Project Objectives
* **Real-World Operations:** Streamline daily order processing through an intuitive POS interface, automate stock deductions, monitor low-stock alerts, and log operating expenses.
* **Accurate Accounting & Data Integrity:** Automatically compute **Weighted Average Cost (WAC)** on new stock purchases and freeze unit costs at the time of sale for accurate net profit reporting.
* **Data-Driven Decision Making:** Generate Profit & Loss (P&L) reports and automated **Business Insights** across custom date ranges.

---

## ✨ Key Features

1. **🛒 Point of Sale (POS – Vietnamese-Japanese Fusion UI)**
   * Interactive product card grid featuring item images, pricing, and real-time stock status badges.
   * Fast cart controls (`+` / `−`), live bill calculation (discounts & delivery fees), and automatic inventory deduction upon order confirmation.
2. **📦 Inventory & Stock Management**
   * Tracks total packs in stock, inventory valuation, and low-stock alerts by SKU.
   * Automatically recalculates **Weighted Average Cost (WAC)** whenever new batches are purchased.
   * Supports logging damaged/sampled goods (`Waste`) and manual stock adjustments (`Adjustment`).
3. **🥟 Product Catalog & Expense Tracking**
   * Manage Gyoza flavors (SKU, selling price, reorder level, product image URL).
   * Record operating expenses (delivery fees, packaging, marketing, etc.).
4. **📊 P&L Dashboard & Automated Business Insights**
   * Tracks 4 core financial KPIs: **Net Sales**, **Cost of Goods Sold (COGS)**, **Operating Expenses**, and **Net Profit**.
   * Interactive Plotly visualizations for daily revenue trends and sales channel breakdown (`Facebook` vs. `Direct`).
   * Automated insights module calculating **Average Order Value (AOV)**, **Gross Margin %**, **Expense-to-Revenue Ratio**, **Top-Performing SKUs**, and **Repeat Customer Rate**.

---

## 🛠️ Tech Stack
* **Language & Data Processing:** Python, Pandas
* **Database:** SQLite, SQL (Foreign Keys, `CHECK` Constraints, `Trigger` to prevent negative stock)
* **Frontend & Visualization:** Streamlit, Plotly, Custom HTML/CSS

---

## 🗄️ Database Schema (5 Core Tables)
* `products`: Product catalog, SKU, selling price, Weighted Average Cost (WAC), and reorder thresholds.
* `orders`: Order headers, customer details, sales channel, discounts, and delivery fees.
* `order_items`: Line-item details freezing `unit_price` and `unit_cost` at the moment of sale.
* `inventory_logs`: Full stock movement ledger (`Purchase`, `Sale`, `Waste`, `Adjustment`) protected by a negative-stock prevention `Trigger`.
* `expenses`: Non-inventory operating expense records.

---

## 📁 Project Structure
```text
Gyoza-Business-Management/
├── .streamlit/
│   └── config.toml        # Vietnamese-Japanese Fusion theme configuration
├── app.py                 # Main application (POS, Inventory, P&L Dashboard & Insights)
├── init_db.py             # SQLite initialization script (schema, constraints, triggers)
├── requirements.txt       # Python dependencies
└── .gitignore             # Excludes virtual environment (.venv) and live database (gyoza.db)
