# 🛒 User Journey Funnel Analysis — E-Commerce Conversion Funnel

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey)](https://www.sqlite.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)](https://powerbi.microsoft.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)](https://pandas.pydata.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Clustering-orange)](https://scikit-learn.org/)

## 📌 Project Overview

This project analyzes a synthetic e-commerce dataset of **50,000 users** moving through a 5-stage conversion funnel — **Visit → Signup → Add to Cart → Checkout → Purchase** — to identify where users drop off, why, and what actions the business should take.

**The core finding:** 65% of users who add an item to their cart never reach checkout — the single biggest revenue leakage point in the funnel. This project traces that insight from raw data generation through SQL analysis, Python EDA/ML, and a 6-page Power BI dashboard, ending with prioritized, actionable business recommendations.

---

## 🖼️ Project Architecture

![Architecture Diagram](images/architecture_diagram.png)

---

## 🎯 Business Problem

> "Out of all the people who visit our website, only ~5.6% become paying customers. Where exactly are we losing them, why, and what should we do about it?"

This project answers that question using a full analytics workflow: **data generation → cleaning → SQL → Python (EDA, cohort analysis, clustering) → Power BI dashboard → business recommendations**.

---

## 📊 Key Insights

| Insight | Finding |
|---|---|
| 🔴 **Biggest Leakage Point** | Add to Cart → Checkout: **65% drop-off** |
| 📱 **Mobile Paradox** | Mobile converts lowest (4.66%) but drives **47% of revenue** |
| 💸 **Marketing Inefficiency** | Paid Ads = highest traffic (17,500) but lowest conversion (3.66%) |
| ✅ **Best Channel** | Organic Search converts highest (7.60%); Email retains best (60% at Signup) |
| 🏙️ **Geographic Premium** | Metro cities (Mumbai, Bangalore) show highest AOV (~₹2,200-2,300) |
| 👥 **Recovery Segment** | "Cart Abandoners" = 19% of users — highest-priority retargeting group |

📄 Full write-up: [`reports/business_insights_report.md`](reports/business_insights_report.md)

---

## 🗂️ Project Structure
user-journey-funnel-analysis/

│

├── data/

│   ├── raw/                          # Original generated dataset (with quality issues)

│   └── processed/                    # Cleaned dataset + user segments

│

├── sql/

│   ├── 01_create_table.sql           # Schema definition

│   ├── 02_funnel_analysis.sql        # Funnel counts, conversion, drop-off

│   ├── 03_segment_analysis.sql       # Device, traffic source, location segments

│   └── 04_revenue_analysis.sql       # Revenue metrics

│

├── notebooks/

│   ├── 01_data_cleaning.ipynb        # Data quality fixes

│   ├── 02_exploratory_analysis.ipynb # EDA + 7 visualizations

│   ├── 03_funnel_retention_cohort.ipynb  # Funnel calc, cohort analysis, retention

│   └── 04_customer_segmentation.ipynb    # K-Means clustering

│

├── scripts/

│   ├── generate_dataset.py           # Synthetic data generator

│   └── load_to_sqlite.py             # Loads clean data into SQLite

│

├── powerbi/

│   └── User_Journey_Funnel_Dashboard.pbix

│

├── images/                           # All charts & dashboard screenshots

├── reports/

│   └── business_insights_report.md   # Full business analysis write-up

│

├── requirements.txt

├── README.md

└── .gitignore

---

## 🛠️ Tools & Technologies

- **Python**: pandas, numpy, matplotlib, seaborn, scikit-learn
- **SQL**: SQLite (CTEs, window functions, conditional aggregation)
- **Power BI**: DAX measures, data modeling, interactive dashboards
- **Techniques**: Data cleaning, EDA, funnel analysis, cohort analysis, K-Means clustering, A/B-style segment comparison

---

## 🔄 How This Project Was Built (Pipeline)

1. **Data Generation** (`scripts/generate_dataset.py`) — Created a realistic synthetic dataset of 50,000 users with built-in business patterns (device-based drop-off, channel-based conversion differences, city-based spending patterns) and intentional data quality issues (duplicates, missing values, inconsistent formatting, outliers).

2. **Data Cleaning** (`notebooks/01_data_cleaning.ipynb`) — Removed ~1,180 duplicates, standardized text formatting across device/traffic/location fields, handled missing values, converted data types, and capped outlier purchase amounts using the IQR method.

3. **SQL Analysis** (`sql/*.sql`) — Loaded cleaned data into SQLite and wrote 11 queries covering funnel stage counts, conversion/drop-off rates (using `LAG()` window functions), and segment analysis by device, traffic source, and location.

4. **Python Analysis** (`notebooks/02-04`) — Performed EDA with 7+ visualizations, calculated time-to-purchase, ran weekly cohort analysis, computed stage-to-stage retention by traffic source, and applied K-Means clustering to segment users into 4 behavioral groups.

5. **Power BI Dashboard** (`powerbi/*.pbix`) — Built a 6-page interactive dashboard (Executive Overview, Funnel Analysis, Device Analysis, Traffic Source Analysis, Geographic Analysis, Recommendations) with custom DAX measures and conditional formatting highlighting the key leakage point.

6. **Business Insights Report** (`reports/business_insights_report.md`) — Synthesized all findings into a stakeholder-ready report with prioritized, Impact-vs-Effort-ranked recommendations.

---

## 📈 Dashboard Preview

### Executive Overview
![Executive Overview](images/dashboard_executive_overview.png)

### Funnel Analysis
![Funnel Analysis](images/dashboard_funnel_analysis.png)

### Device Analysis
![Device Analysis](images/dashboard_device_analysis.png)

### Traffic Source Analysis
![Traffic Source Analysis](images/dashboard_traffic_source.png)

### Geographic Analysis
![Geographic Analysis](images/dashboard_geographic.png)

### Recommendations
![Recommendations](images/dashboard_recommendations.png)

---

## 💡 Top Recommendations

| Recommendation | Impact | Effort |
|---|---|---|
| Simplify mobile checkout flow | Very High | Medium |
| Cart abandonment retargeting campaign | High | Low-Medium |
| Add trust badges & show total cost early | High | Low |
| Introduce guest checkout | Very High | Medium-High |
| Reallocate Paid Ads budget to Organic/Email | Medium-High | Low |

📄 Full recommendations with reasoning: [`reports/business_insights_report.md`](reports/business_insights_report.md)

---

## 🚀 How to Run This Project

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/user-journey-funnel-analysis.git
cd user-journey-funnel-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the dataset
python scripts/generate_dataset.py

# 4. Run the cleaning notebook
jupyter notebook notebooks/01_data_cleaning.ipynb

# 5. Load data into SQLite
python scripts/load_to_sqlite.py

# 6. Run SQL queries in sql/ using DB Browser for SQLite or Python

# 7. Run analysis notebooks 02-04

# 8. Open powerbi/User_Journey_Funnel_Dashboard.pbix in Power BI Desktop
```

---

## 📬 Contact

**KURMI KEERTHIKA**
📧 kurmikeerthika27@gmail.com

---

*This project uses a synthetically generated dataset designed to model realistic e-commerce user behavior patterns for educational and portfolio purposes.*