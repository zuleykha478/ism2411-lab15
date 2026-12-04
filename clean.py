"""
Reflection — Module 14 Lab: Clean a Messy Sales CSV

1. Most ambiguous cleaning decision (drop vs. fill vs. flag):
   Flagging or deciding how to handle edge-case records (like negative values or
   unusual entries) feels most ambiguous because a number that looks like an error
   might actually represent a valid business event, such as a return or refund.
   Before deciding whether to drop, fill, or flag a record, I would want to check
   the data dictionary, ask how returns/adjustments are logged in the source system,
   and inspect surrounding fields like order IDs, dates, or customer IDs.

2. Comments & explaining why:
   Someone unfamiliar with the dataset needs to know the business reasoning behind
   each cleaning rule—not just which pandas method was called. Writing comments
   that explain why a column is dropped, imputed, or kept (such as keeping negative
   revenue rows as returns while filtering out placeholder quantities like 9999)
   makes the cleaning logic transparent and reproducible.

3. Most surprising finding after describe():
   Seeing extreme outliers and mismatched ranges—such as an absurdly high
   quantity_sold value like 9,999 alongside negative values and wide spread—stood
   out most compared to initial expectations. It showed how manual entry or
   placeholder values can skew summary statistics if you only check column types
   and missing counts.
"""

import pandas as pd


def main():
    df = pd.read_csv("data/messy_sales.csv")
    print("=== Initial .info() ===")
    print(df.info())
    print("\n=== Initial Missing Values ===")
    print(df.isnull().sum())

    df.columns = df.columns.str.lower().str.replace(" ", "_")
    print("\n=== Standardized Columns ===")
    print(list(df.columns))

    before_drop_shape = df.shape
    df = df.dropna(subset=["order_id", "order_date"])

    for col in df.select_dtypes(include=["number"]).columns:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].fillna(df[col].mean())

    after_drop_shape = df.shape
    print(f"\nShape before dropping missing order_id/order_date: {before_drop_shape}")
    print(f"Shape after dropping missing order_id/order_date: {after_drop_shape}")
    print("\nMissing values after initial handling:")
    print(df.isnull().sum())

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    nat_count = df["order_date"].isna().sum()
    print(f"\nNumber of NaT values in order_date after conversion: {nat_count}")

    df["unit_price"] = (
        df["unit_price"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce").astype(float)

    if df["quantity_sold"].isna().sum() > 0:
        df["quantity_sold"] = df["quantity_sold"].fillna(0)
    df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce").fillna(0).astype(int)

    df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

    print("\n=== Updated .dtypes ===")
    print(df.dtypes)

    dup_count = df.duplicated().sum()
    print(f"\nDuplicate rows found: {dup_count}")
    if dup_count > 0:
        df = df.drop_duplicates()
    print(f"Shape after duplicate check: {df.shape}")

    print("\n=== Summary Statistics (.describe()) ===")
    print(df.describe(include="all"))

    df = df[df["quantity_sold"] != 9999]
    print(f"\nShape after removing quantity_sold == 9999 placeholder rows: {df.shape}")

    df.to_csv("data/clean_sales.csv", index=False)

    reloaded_default = pd.read_csv("data/clean_sales.csv")
    print("\n=== Reloaded without parse_dates (.info()) ===")
    print(reloaded_default.info())

    reloaded_parsed = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
    print("\n=== Reloaded with parse_dates=['order_date'] (.info()) ===")
    print(reloaded_parsed.info())


if __name__ == "__main__":
    main()
