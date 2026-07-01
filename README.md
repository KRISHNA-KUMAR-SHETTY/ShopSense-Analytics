# ShopSense Analytics: Retail Customer Intelligence Platform
### An End-to-End Data Analytics Portfolio Project

**Author:** Krishna Kumar Shetty | Associate Data Analyst  
**Stack:** Python · SQL · Power BI · PostgreSQL / MySQL / SQL Server  
**Dataset:** 3,900 Customer Records · 18 Attributes · Retail Domain

---

## 🧩 Business Problem

A retail company operating across multiple product categories (Clothing, Accessories, Footwear, Outerwear) wants to move from gut-feel decisions to **data-driven strategy**. Specifically, the business needs answers to:

- Which customer segments drive the most revenue?
- Does the subscription programme justify its cost?
- Are discounts growing revenue or eroding margins?
- Which products and categories deserve more investment?
- How can we improve customer retention and increase lifetime value?

This project delivers a complete analytical pipeline — from raw transactional data to an interactive Power BI dashboard — that answers these questions with evidence.

---

## 🗂️ Project Structure

```
ShopSense-Analytics/
│
├── 📁 data/
│   └── customer_shopping_behavior.csv      # Raw dataset (3,900 records)
│
├── 📁 notebooks/
│   └── shopsense_eda_analysis.ipynb        # Full EDA & feature engineering
│
├── 📁 sql/
│   └── shopsense_sql_insights.sql          # 15 business queries (PostgreSQL)
│
├── 📁 dashboard/
│   └── retail_pulse_dashboard.pbix         # Power BI interactive dashboard
│
├── 📁 docs/
│   ├── interview_prep.md                   # Interview Q&A documentation
│   ├── project_report.md                   # Executive summary report
│   └── data_dictionary.md                  # Column definitions & schema
│
├── README.md                               # This file
├── ATTRIBUTION.md                          # Original project attribution (MIT)
├── requirements.txt                        # Python dependencies
├── .env.example                            # Database credential template
└── LICENSE                                 # MIT License
```

---

## 📊 Dataset Schema

| Column | Type | Description |
|---|---|---|
| `customer_id` | Integer | Unique customer identifier |
| `age` | Integer | Customer age (18–70) |
| `gender` | String | Male / Female |
| `item_purchased` | String | Product name (25 unique items) |
| `category` | String | Product category (Clothing, Accessories, Footwear, Outerwear) |
| `purchase_amount` | Integer | Transaction value in USD ($20–$100) |
| `location` | String | US state (50 states) |
| `size` | String | Product size (S, M, L, XL) |
| `color` | String | Product color (25 options) |
| `season` | String | Purchase season (Spring, Summer, Fall, Winter) |
| `review_rating` | Float | Customer rating (2.5–5.0) |
| `subscription_status` | String | Active subscription (Yes / No) |
| `shipping_type` | String | Delivery method (6 types) |
| `discount_applied` | String | Whether a discount was used (Yes / No) |
| `previous_purchases` | Integer | Number of prior orders (1–50) |
| `payment_method` | String | Payment type (6 options incl. PayPal, Credit Card) |
| `frequency_of_purchases` | String | Self-reported buying frequency (7 levels) |

---

## ⚙️ Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/KRISHNA-KUMAR-SHETTY/ShopSense-Analytics.git
cd ShopSense-Analytics
```

### 2. Create and Activate a Virtual Environment *(recommended)*
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Database Credentials
```bash
# Copy the template and edit with your actual credentials
cp .env.example .env
# Then open .env and fill in your database details
```

### 5. Run the Jupyter Notebook
```bash
jupyter notebook notebooks/shopsense_eda_analysis.ipynb
```
Run all cells sequentially (Kernel → Restart & Run All).  
The notebook will:
- Load and clean the data
- Engineer new features
- Generate all 12 visualisations
- Display a KPI summary table
- Export the clean data to your SQL database (Section 7)

### 6. Run SQL Queries
Open `sql/shopsense_sql_insights.sql` in your SQL client (pgAdmin, DBeaver, SQL Server Management Studio, etc.) and execute the 15 queries against the `shopsense_db` database.

### 7. Open the Power BI Dashboard
1. Launch **Power BI Desktop**
2. Open `dashboard/retail_pulse_dashboard.pbix`
3. Update the data source connection to point to your local database
4. Refresh the data

---

## 🔑 Key Findings & KPIs

| Metric | Value |
|---|---|
| Total Revenue | ~$233,100 |
| Total Customers | 3,900 |
| Average Order Value | ~$59.76 |
| Average Review Rating | 3.75 / 5.00 |
| Subscription Rate | ~27.3% |
| Discount Adoption Rate | ~42.9% |
| Loyal Customer Share (>10 orders) | ~80% |
| Top Revenue Category | Clothing |
| Best Revenue Season | Fall |

### Business Insights
1. **Loyal customers (>10 orders)** make up ~80% of the base but don't spend more per order — loyalty is frequency-driven, not ticket-driven.
2. **Subscribers don't dramatically outspend non-subscribers**, suggesting the subscription is valued for access benefits rather than spend incentives.
3. **Discounts and Promo Codes are always applied together** (100% correlation) — effectively one promotion, indicating a simplification opportunity.
4. **Outerwear commands the highest average order value** despite lower volume — a premium upsell opportunity.
5. **PayPal is the top payment method**, relevant for checkout UX prioritisation.

---

## 📐 Analytical Workflow

```
Raw CSV
   │
   ▼
[Python — shopsense_eda_analysis.ipynb]
   ├── Data Profiling (shape, types, nulls, duplicates)
   ├── Data Cleaning (null imputation, column normalisation, range validation)
   ├── Feature Engineering (age_group, loyalty_tier, spend_tier, etc.)
   └── EDA (12 visualisations + KPI table)
   │
   ▼
[SQL — shopsense_sql_insights.sql]
   └── 15 Business Queries (Revenue, Segmentation, Seasonal, Shipping, HVC)
   │
   ▼
[Power BI Dashboard]
   └── Interactive dashboard with slicers, KPI cards, and trend charts
```

---

## 🗣️ Interview Preparation

See [`docs/interview_prep.md`](docs/interview_prep.md) for a comprehensive Q&A guide covering:
- Business problem framing
- Data cleaning decisions
- Feature engineering rationale
- EDA insights
- SQL query explanations
- Dashboard design choices
- Business recommendations

---

## 📄 License & Attribution

This project is distributed under the **MIT License**.  
See [`LICENSE`](LICENSE) for full text.

The original project that inspired this work was created by **Amlan Mohanty** and is also released under the MIT License.  
See [`ATTRIBUTION.md`](ATTRIBUTION.md) for the complete attribution notice.

---

## 👤 About the Author

**Krishna Kumar Shetty**  
Associate Data Analyst

> Passionate about transforming raw data into clear, actionable business intelligence. Skilled in the full analytics stack from data wrangling and SQL to visualisation and storytelling.

**Skills:** Python · SQL · Pandas · NumPy · Power BI · Excel · Data Cleaning · ETL Testing · Snowflake  

📧 [krishnakumarshetty06@gmail.com](mailto:krishnakumarshetty06@gmail.com)  
🔗 [github.com/KRISHNA-KUMAR-SHETTY](https://github.com/KRISHNA-KUMAR-SHETTY)

---

*If this project was helpful, please consider giving it a ⭐ on GitHub!*
