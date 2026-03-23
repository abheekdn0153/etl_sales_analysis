import pandas as pd

df = pd.read_csv("data/daily_sales.csv")

print("BEFORE removing duplicates:")
print(df)

df = df.drop_duplicates(subset="transaction_id")
df["store_location"] = df["store_location"].fillna("UNKNOWN")
df = df[(df["quantity"] > 0) & (df["price"] > 0)]
def parse_date(value):
    try:
        value = str(value)

        # Case 1: YYYY-MM-DD
        if "-" in value and value.startswith("20"):
            return pd.to_datetime(value, format="%Y-%m-%d", errors="coerce").date()

        # Case 2: DD-MM-YYYY
        elif "-" in value and value.count("-") == 2:
            return pd.to_datetime(value, format="%d-%m-%Y", errors="coerce").date()

        # Case 3: YYYY/MM/DD
        elif "/" in value:
            return pd.to_datetime(value, format="%Y/%m/%d", errors="coerce").date()

        else:
            return pd.to_datetime(value, errors="coerce").date()

    except:
        return None

print("\nAFTER removing duplicates:")
print(df)
