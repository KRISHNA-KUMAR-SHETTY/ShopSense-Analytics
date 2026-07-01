# RetailPulse — Data Dictionary

**Database:** `retail_pulse` | **Table:** `customer` | **Records:** 3,900 | **Columns (after cleaning):** 19

---

## Raw Columns (Original Dataset)

| # | Column Name | SQL Type | Sample Values | Description |
|---|---|---|---|---|
| 1 | `customer_id` | INTEGER | 1–3900 | Unique identifier per customer record |
| 2 | `age` | INTEGER | 18–70 | Customer age in years. Mean: 44.1 |
| 3 | `gender` | VARCHAR | Male, Female | 68% Male, 32% Female |
| 4 | `item_purchased` | VARCHAR | Blouse, Jeans… | Product name. 25 unique items |
| 5 | `category` | VARCHAR | Clothing, Accessories, Footwear, Outerwear | 4 categories |
| 6 | `purchase_amount` | INTEGER | 20–100 | Transaction value in USD |
| 7 | `location` | VARCHAR | Kentucky, Maine… | US state. 50 unique values |
| 8 | `size` | VARCHAR | S, M, L, XL | Product size |
| 9 | `color` | VARCHAR | Gray, Maroon… | Product colour. 25 unique values |
| 10 | `season` | VARCHAR | Spring, Summer, Fall, Winter | Purchase season |
| 11 | `review_rating` | FLOAT | 2.5–5.0 | Customer rating. 37 nulls imputed with category median |
| 12 | `subscription_status` | VARCHAR | Yes, No | Active subscription flag |
| 13 | `shipping_type` | VARCHAR | Express, Free Shipping… | Delivery method (6 types) |
| 14 | `discount_applied` | VARCHAR | Yes, No | Whether discount was used |
| 15 | `previous_purchases` | INTEGER | 1–50 | Prior purchase count |
| 16 | `payment_method` | VARCHAR | PayPal, Credit Card… | Payment type (6 options) |
| 17 | `frequency_of_purchases` | VARCHAR | Weekly, Monthly… | Self-reported buying frequency (7 levels) |

---

## Engineered Columns

| # | Column | Logic | Business Purpose |
|---|---|---|---|
| 18 | `age_group` | `pd.cut(age, [17,30,45,60,100])` | Demographic segmentation |
| 19 | `age_group_short` | Abbreviated label from age_group | Chart axes / SQL GROUP BY |
| 20 | `purchase_interval_days` | Mapped from frequency text | Numeric engagement scoring |
| 21 | `estimated_annual_orders` | `365 / purchase_interval_days` | Revenue projection |
| 22 | `loyalty_tier` | New(<=1) / Returning(2-10) / Loyal(>10) | CRM segmentation |
| 23 | `spend_tier` | Budget / Mid-range / Premium (33rd/67th pct) | Offer personalisation |
| 24 | `is_discount_user` | `discount_applied == 'YES'` | Promotional analysis |

---

## Dropped Column

| Column | Reason |
|---|---|
| `promo_code_used` | 100% identical to `discount_applied` — confirmed programmatically and dropped |

---

## Key Value Distributions

### Gender
| Value | Count | % |
|---|---|---|
| Male | 2,652 | 68.0% |
| Female | 1,248 | 32.0% |

### Category
| Value | Count | % |
|---|---|---|
| Clothing | 1,737 | 44.5% |
| Accessories | 1,240 | 31.8% |
| Footwear | 599 | 15.4% |
| Outerwear | 324 | 8.3% |

### Season
| Value | Count | % |
|---|---|---|
| Spring | 999 | 25.6% |
| Summer | 955 | 24.5% |
| Fall | 975 | 25.0% |
| Winter | 971 | 24.9% |

### Subscription Status
| Value | Count | % |
|---|---|---|
| No | 2,847 | 73.0% |
| Yes | 1,053 | 27.0% |

---

## Numeric Summary

| Column | Min | Max | Mean | Median | Std |
|---|---|---|---|---|---|
| `age` | 18 | 70 | 44.07 | 44 | 15.21 |
| `purchase_amount` | 20 | 100 | 59.76 | 60 | 23.69 |
| `review_rating` | 2.5 | 5.0 | 3.75 | 3.80 | 0.72 |
| `previous_purchases` | 1 | 50 | 25.35 | 25 | 14.45 |

---
*RetailPulse: Consumer Intelligence Platform · Krishna Kumar Shetty*
