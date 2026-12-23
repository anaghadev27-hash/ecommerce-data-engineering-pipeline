
import pandas as pd
import sqlite3
from pathlib import Path

DATA_FILE = "data/orders.csv"
DB_FILE = "ecommerce.db"


def extract():
    """Read raw order data."""
    return pd.read_csv(DATA_FILE)


def transform(df):
    """Clean and prepare order data."""
    df = df.drop_duplicates()
    df = df.dropna()

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    df = df.dropna()
    df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]

    df["total_amount"] = df["quantity"] * df["unit_price"]
    return df


def load(df):
    """Load cleaned data into SQLite."""
    with sqlite3.connect(DB_FILE) as conn:
        df.to_sql("orders", conn, if_exists="replace", index=False)


def main():
    Path("data").mkdir(exist_ok=True)

    orders = extract()
    cleaned_orders = transform(orders)
    load(cleaned_orders)

    print("ETL pipeline completed successfully!")
    print(f"Processed {len(cleaned_orders)} orders.")


if __name__ == "__main__":
    main()
