# Customer Churn Analysis — Power BI, Python & SQL

Business Analyst portfolio project analysing telecom customer churn: who leaves, which segments are at risk, and where retention effort should be focused.

![Churn dashboard](dashboard/dashboard.png)

## Business problem
Churn reduces recurring revenue and raises acquisition cost. This project identifies churn drivers by contract type, tenure, monthly charges, payment method and services, so retention offers can be targeted instead of blanket discounts.

## Data source (real Kaggle dataset)
- Telco Customer Churn — Kaggle: https://www.kaggle.com/datasets/blastchar/telco-customer-churn
- Download the CSV from Kaggle and place it in a local `data/` folder as `telco_churn.csv` (raw data is not redistributed here; follow the dataset licence on Kaggle).

## Tools
- **Power BI** — dashboard, DAX measures (`dashboard/dax_measures.md`), slicers by contract / tenure / payment method
- **Python (pandas)** — cleaning and exploratory analysis (`python/churn_analysis.py`)
- **SQL** — KPI and segment queries (`sql/churn_queries.sql`)
- **Excel** — data validation checks and pivot-style summaries before modelling

## KPIs
- Churn rate % = churned customers / total customers
- Monthly revenue at risk = sum of monthly charges of churned customers
- Average tenure and average monthly charges, churned vs retained
- Churn rate by contract type, payment method and tenure band

## Method
1. Clean: fix `TotalCharges` blanks, standardise Yes/No fields, check duplicates and missing values.
2. Explore in Python: churn by segment, tenure and charges distributions.
3. Validate the same KPIs in SQL so dashboard numbers reconcile.
4. Build the Power BI dashboard with the DAX measures in `dashboard/dax_measures.md`.

## Recommendations framework
- Prioritise month-to-month, low-tenure customers for onboarding and retention offers.
- Review pricing/value for high monthly-charge segments with high churn.
- Promote longer contracts and automatic payment where churn is lower.
- Track churn rate and revenue at risk monthly as the retention KPI set.

## Repository structure
- `dashboard/dashboard.png` — dashboard screenshot
- `dashboard/dax_measures.md` — Power BI DAX measures
- `python/churn_analysis.py` — pandas EDA script
- `sql/churn_queries.sql` — SQL KPI queries
