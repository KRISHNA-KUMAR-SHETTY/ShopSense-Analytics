# RetailPulse: Consumer Intelligence Platform
## Project Report — Executive Summary

**Prepared by:** Krishna Kumar Shetty, Associate Data Analyst  
**Project Type:** End-to-End Retail Analytics Portfolio Project

---

## 1. Executive Summary

This report presents findings from a comprehensive analysis of 3,900 retail customer purchase records across four product categories. Using Python for data preparation and EDA, SQL for business intelligence, and Power BI for interactive visualisation, the project produced actionable insights across five strategic dimensions: revenue distribution, product performance, customer segmentation, promotional effectiveness, and loyalty programme engagement.

**Total Revenue:** ~$233,100 | **Unique Customers:** 3,900 | **Average Order Value:** $59.76

---

## 2. Methodology

| Stage | Tool | Key Activities |
|---|---|---|
| Data Ingestion | Python (pandas) | Load CSV, profile shape/types/nulls |
| Data Cleaning | Python (pandas) | Null imputation, deduplication, type normalisation |
| Feature Engineering | Python (pandas) | 5 new analytical columns |
| EDA & Visualisation | matplotlib, seaborn | 12 charts + KPI table |
| Business Analysis | SQL (PostgreSQL) | 15 analytical queries |
| Dashboard | Power BI | Interactive 2-page dashboard |

---

## 3. Key Performance Indicators

| KPI | Value |
|---|---|
| Total Revenue | ~$233,100 |
| Average Order Value | $59.76 |
| Subscription Rate | 27.3% |
| Average Review Rating | 3.75 / 5.00 |
| Loyal Customer Share | ~80% (>10 orders) |
| Discount Adoption Rate | 43% |
| Top Revenue Category | Clothing (44.5%) |
| Top Payment Method | PayPal (17.4%) |

---

## 4. Key Findings

### 4.1 Revenue Distribution
- Male customers generate 68% of revenue — proportional to their 68% base share; per-customer spend is equal
- Gen X (46–60) and Millennials (31–45) are the top revenue cohorts
- Seasonal volumes are nearly equal (~25% each) — stable year-round demand

### 4.2 Product & Category Performance
- Clothing dominates (1,737 orders, 44.5% revenue)
- Outerwear achieves highest average order value despite lowest volume — underinvested premium segment
- Top products span Clothing and Accessories — healthy portfolio diversity

### 4.3 Customer Segmentation
- ~80% of customers are Loyal (>10 prior orders) — strong historical retention
- Loyalty tier does NOT predict per-order spend — loyal customers contribute via frequency, not ticket size
- Premium-tier spenders exist across all loyalty tiers including New customers

### 4.4 Promotional Effectiveness
- 43% of transactions used a discount
- `Discount Applied` = `Promo Code Used` for 100% of rows — single undifferentiated promotion
- Discounted transactions do not significantly exceed full-price spend per category

### 4.5 Subscription Programme
- 27.3% subscription rate — below 30–40% industry benchmark
- Subscribers do not meaningfully outspend non-subscribers per transaction

---

## 5. Strategic Recommendations

1. **VIP Programme for Loyal Tier** — Introduce tiered benefits to increase basket size (expected: 10–15% AOV uplift)
2. **Outerwear Marketing Investment** — Premium segment with high AOV, low volume (expected: 20–30% volume increase)
3. **Redesign Promotion Strategy** — Decouple discounts and promo codes for channel-specific ROI measurement
4. **Strengthen Subscription Value** — Add spend-linked benefits to grow 27% rate toward 35%
5. **New Customer Second-Purchase Campaign** — 7-day trigger for Budget-tier first-time buyers (expected: 15–20% retention lift)

---

## 6. Technical Deliverables

| File | Location |
|---|---|
| EDA Notebook | `notebooks/retail_pulse_eda_analysis.ipynb` |
| SQL Queries (15) | `sql/retail_pulse_sql_insights.sql` |
| Power BI Dashboard | `dashboard/retail_pulse_dashboard.pbix` |
| Data Dictionary | `docs/data_dictionary.md` |
| Interview Guide | `docs/interview_prep.md` |

---

## 7. Limitations & Next Steps

**Limitations:** No transaction timestamp (no cohort/time-series analysis), no product cost data (no margin analysis), synthetic/anonymised dataset.

**Proposed Enhancements:**
- RFM scoring model
- Predictive subscription conversion model
- Geographic choropleth in Power BI
- Automated reporting pipeline (papermill + Power BI REST API)
- Snowflake integration for production analytics

---
*Krishna Kumar Shetty · [krishnakumarshetty06@gmail.com](mailto:krishnakumarshetty06@gmail.com) · [github.com/KRISHNA-KUMAR-SHETTY](https://github.com/KRISHNA-KUMAR-SHETTY)*
