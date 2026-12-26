# Power BI DAX Measures — Customer Churn

Table name assumed: `telco_churn`. Paste each measure into Power BI Desktop (Modelling > New measure).

```DAX
Total Customers = COUNTROWS(telco_churn)

Churned Customers =
CALCULATE([Total Customers], telco_churn[Churn] = "Yes")

Churn Rate % =
DIVIDE([Churned Customers], [Total Customers])

Monthly Revenue at Risk =
CALCULATE(SUM(telco_churn[MonthlyCharges]), telco_churn[Churn] = "Yes")

Avg Monthly Charges = AVERAGE(telco_churn[MonthlyCharges])

Avg Tenure (Months) = AVERAGE(telco_churn[tenure])

Retained Customers = [Total Customers] - [Churned Customers]
```

## Dashboard layout
- KPI cards: Total Customers, Churned Customers, Churn Rate %, Monthly Revenue at Risk
- Bar chart: Churn Rate % by Contract
- Bar chart: Churn Rate % by PaymentMethod
- Column chart: customers by tenure band, split by Churn
- Slicers: Contract, PaymentMethod, InternetService, gender
- Screenshot: `dashboard.png` in this folder

## Excel checks before modelling
- Remove duplicates on `customerID` (Data > Remove Duplicates)
- Convert `TotalCharges` to number; filter blanks
- PivotTable: Rows = Contract, Values = count of customerID and average of MonthlyCharges
