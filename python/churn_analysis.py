"""Customer churn EDA.
Dataset: Kaggle Telco Customer Churn
https://www.kaggle.com/datasets/blastchar/telco-customer-churn
Place the downloaded CSV at data/telco_churn.csv and run:
    python python/churn_analysis.py
"""
import pandas as pd

DATA_PATH = "data/telco_churn.csv"


def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.drop_duplicates(subset="customerID")
    return df


def churn_rate(df, column):
    result = (
        df.assign(churned=(df["Churn"] == "Yes").astype(int))
        .groupby(column)["churned"]
        .agg(customers="count", churn_rate_pct=lambda s: round(100 * s.mean(), 2))
        .sort_values("churn_rate_pct", ascending=False)
    )
    return result


def main():
    df = load_data()
    print(f"Rows: {len(df)}  Columns: {len(df.columns)}")
    print("Missing values per column:")
    print(df.isna().sum()[df.isna().sum() > 0])
    churned = df[df["Churn"] == "Yes"]
    print(f"Overall churn rate: {100 * len(churned) / len(df):.2f}%")
    print(f"Monthly revenue at risk: {churned['MonthlyCharges'].sum():,.2f}")
    for column in ["Contract", "PaymentMethod", "InternetService", "gender"]:
        print(f"\nChurn by {column}")
        print(churn_rate(df, column))
    df["tenure_band"] = pd.cut(
        df["tenure"], bins=[-1, 12, 24, 48, 100],
        labels=["0-12", "13-24", "25-48", "49+"],
    )
    print("\nChurn by tenure band")
    print(churn_rate(df, "tenure_band"))
    print("\nChurned vs retained profile")
    print(df.groupby("Churn")[["tenure", "MonthlyCharges"]].mean().round(2))


if __name__ == "__main__":
    main()
