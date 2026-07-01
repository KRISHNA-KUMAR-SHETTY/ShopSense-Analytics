# RetailPulse — Interview Preparation Guide

**Project:** RetailPulse: Consumer Intelligence Platform  
**Author:** Krishna Kumar Shetty · Associate Data Analyst

---

## 1. Business Problem

**Q: Walk me through the business problem you solved.**

**A:** A retail company with data across four product categories (Clothing, Accessories, Footwear, Outerwear) needed to move from gut-feel decisions to data-driven strategy. Key questions included: which customer segments drive most revenue, whether the subscription programme generates incremental spend, whether discounts grow revenue or erode margins, and how to improve retention. This project delivers a full analytical pipeline — cleaned data, SQL business intelligence, and a Power BI dashboard — that answers these with evidence.

---

## 2. Dataset

**Q: Describe your dataset.**

**A:** 3,900 anonymised customer purchase records across 18 attributes in three groups:
- **Demographics:** Age (18–70), Gender, Location (50 US states)
- **Transaction:** Product, Category, Purchase Amount ($20–$100), Season, Shipping, Payment
- **Engagement:** Subscription status, Discount usage, Review rating, Prior purchases, Purchase frequency

**Q: What data quality issues did you find?**

**A:** Two issues:
1. **37 missing Review Ratings (0.95%)** — imputed with category-level median
2. **`Promo Code Used` = `Discount Applied` for all 3,900 rows** — validated programmatically and dropped

---

## 3. Data Cleaning

**Q: Why category-median imputation for review ratings?**

**A:** Category median is contextually more accurate than the global median because quality perceptions differ between Clothing and Footwear. Median is preferred over mean because ratings can be skewed by extreme reviews.

**Q: Why did you drop `Promo Code Used`?**

**A:** I confirmed it was 100% identical to `Discount Applied` with: `(df['discount_applied'] == df['promo_code_used']).all()` — returned `True`. Never drop without verification.

**Q: Why `str.strip().str.title()` on categorical columns?**

**A:** Inconsistent casing/whitespace causes silent GROUP BY duplicates — `" Male"` and `"Male"` are treated as separate groups in both Python and SQL.

---

## 4. Feature Engineering

**Q: What new features did you create?**

| Feature | Logic | Purpose |
|---|---|---|
| `age_group` | `pd.cut()`, fixed bins [17,30,45,60,100] | Marketing persona segments |
| `purchase_interval_days` | Dict mapping from frequency text | Numeric engagement scoring |
| `estimated_annual_orders` | `365 / purchase_interval_days` | Revenue projection |
| `loyalty_tier` | New/Returning/Loyal from prior purchases | CRM segmentation |
| `spend_tier` | Budget/Mid-range/Premium via percentiles | Offer personalisation |

**Q: Why `pd.cut()` over `pd.qcut()` for age groups?**

**A:** `pd.cut()` uses fixed, business-defined boundaries that map to standard marketing personas (Gen Z, Millennials, Gen X, Boomers) — directly actionable in ad platforms. `pd.qcut()` creates equal-size buckets with arbitrary boundaries like "18–32.5" that no marketing team can act on.

---

## 5. Key EDA Insights

1. Revenue skews male (68%) but this mirrors the dataset composition — per-customer spend is comparable between genders
2. Loyal customers (>10 orders, ~80% of base) don't spend more per order — loyalty is frequency-driven
3. `Discount Applied` = `Promo Code Used` always — the business runs one undifferentiated promotion
4. Outerwear has the highest average order value despite the lowest volume — an underinvested premium segment
5. Purchase volumes are nearly equal across all four seasons — stable year-round demand base

---

## 6. SQL Queries

**Q: Walk me through a complex query.**

**A:** Q8 — Loyalty Segmentation with percentage:

```sql
WITH segmented AS (
    SELECT customer_id,
           CASE
               WHEN previous_purchases = 1              THEN 'New'
               WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
               ELSE 'Loyal'
           END AS loyalty_tier
    FROM customer
)
SELECT loyalty_tier,
       COUNT(customer_id) AS customer_count,
       ROUND(100.0 * COUNT(customer_id) / SUM(COUNT(customer_id)) OVER (), 2) AS pct_of_total
FROM segmented
GROUP BY loyalty_tier;
```

CTE separates segmentation logic from aggregation. Window function `SUM(COUNT(...)) OVER()` computes grand total without a self-join.

**Q: What new queries did you add?**

Q11: Revenue by all shipping types (logistics cost modelling)  
Q12: Top payment method per age group (checkout UX)  
Q13: Top 10% customers by spend — HVC list for VIP outreach  
Q14: Revenue share by purchase frequency tier  
Q15: Top-performing category per season (inventory planning)

---

## 7. Visualisation Choices

| Chart Type | Used For |
|---|---|
| Histogram + box plot | Purchase amount distribution |
| Grouped bar | Gender × age group revenue |
| Pie chart | Category revenue share (4 segments only) |
| Stacked 100% bar | Shipping preference by age (proportional) |
| Heatmap | Loyalty tier × Spend tier frequency |
| Box plot | Review rating spread by category |

Pie charts avoided for >5 segments. All bar charts include value labels.

---

## 8. Business Recommendations

1. **VIP programme for Loyal tier** — Increase basket size via bundling/upsell (expected: 10–15% AOV uplift)
2. **Invest in Outerwear marketing** — Highest AOV, lowest volume (expected: 20–30% volume increase)
3. **Split the promotion strategy** — Decouple discount and promo code into separate channels for A/B testing
4. **Strengthen subscription value proposition** — Add spend-linked benefits to lift 27% rate closer to 35%
5. **Second-purchase campaign for new Budget-tier customers** — Triggered within 7 days (expected: 15–20% retention improvement)

---

## 9. What Would You Do Next?

1. **RFM scoring model** — Composite loyalty score for Champions/At-Risk segmentation
2. **Cohort analysis** — Needs a transaction date field (not present in current dataset)
3. **Subscription conversion predictor** — Logistic regression on demographics + behaviour
4. **Geographic choropleth** — US state-level revenue map in Power BI
5. **Snowflake integration** — Production analytics layer with dbt transformations
6. **Automated pipeline** — `papermill` weekly run + Power BI REST API refresh

---

*RetailPulse: Consumer Intelligence Platform · Krishna Kumar Shetty*  
*[krishnakumarshetty06@gmail.com](mailto:krishnakumarshetty06@gmail.com)*
