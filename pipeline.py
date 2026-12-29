import sqlite3
import numpy as np
import pandas as pd

def generate_and_load_data(db_path: str = "enterprise_bi.db") -> pd.DataFrame:
    np.random.seed(42)
    n_customers = 500
    customers = pd.DataFrame({
        "customer_id": range(1, n_customers + 1),
        "segment": np.random.choice(["Enterprise", "Mid-Market", "SMB"], n_customers, p=[0.2, 0.35, 0.45]),
        "region": np.random.choice(["North America", "Europe", "APAC", "LATAM"], n_customers),
        "signup_month": np.random.choice(pd.date_range("2025-01-01", "2025-06-01", freq="MS").strftime("%Y-%m"), n_customers)
    })

    months = pd.date_range("2025-01-01", "2025-12-01", freq="MS").strftime("%Y-%m").tolist()
    transactions = []
    tx_id = 1
    for _, row in customers.iterrows():
        active = True
        base_mrr = {"Enterprise": 1200, "Mid-Market": 450, "SMB": 120}[row["segment"]]
        for m in months:
            if m < row["signup_month"] or not active:
                continue
            churn_prob = {"Enterprise": 0.02, "Mid-Market": 0.05, "SMB": 0.09}[row["segment"]]
            if np.random.rand() < churn_prob and m > row["signup_month"]:
                active = False
                status = "Churned"
                amount = 0.0
            else:
                status = "Active"
                amount = round(base_mrr * np.random.uniform(0.9, 1.25), 2)
            transactions.append((tx_id, row["customer_id"], m, amount, status))
            tx_id += 1

    tx_df = pd.DataFrame(transactions, columns=["tx_id", "customer_id", "billing_month", "revenue", "status"])

    with sqlite3.connect(db_path) as conn:
        customers.to_sql("customers", conn, if_exists="replace", index=False)
        tx_df.to_sql("transactions", conn, if_exists="replace", index=False)

    return tx_df

def run_analytical_queries(db_path: str = "enterprise_bi.db") -> pd.DataFrame:
    with open("queries.sql", "r") as f:
        sql_script = f.read()
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(sql_script, conn)

if __name__ == "__main__":
    tx = generate_and_load_data()
    summary = run_analytical_queries()
    summary.to_csv("bi_summary_output.csv", index=False)
    print(f"Pipeline complete: {len(tx)} transactions processed.")
