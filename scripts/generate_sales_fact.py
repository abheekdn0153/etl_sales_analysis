import pandas as pd
import random
from datetime import datetime, timedelta

from logger import get_logger

logger = get_logger("generate_sales_fact")

CATEGORIES = ["Electronics", "Clothing", "Home", "Sports"]
BRANDS = ["BrandA", "BrandB", "BrandC", "BrandD"]
STORES = ["New York", "Los Angeles", "Chicago", "Houston"]
PAYMENTS = ["Credit Card", "Debit Card", "UPI", "Cash"]
CUSTOMERS = ["Regular", "Premium"]

def generate_data(rows=10000):
    data = []
    start_date = datetime(2023, 1, 1)

    for i in range(rows):
        quantity = random.randint(1, 5)
        price = random.choice([99.99, 199.99, 299.99, 499.99])
        discount = random.choice([0, 5, 10, 15])

        revenue = round(quantity * price * (1 - discount / 100), 2)
        sale_date = start_date + timedelta(days=random.randint(0, 500))

        data.append({
            "transaction_id": f"TXN{i+10000}",
            "product_id": f"P{random.randint(1, 200):03d}",
            "category": random.choice(CATEGORIES),
            "brand": random.choice(BRANDS),
            "store_location": random.choice(STORES),
            "customer_type": random.choice(CUSTOMERS),
            "payment_method": random.choice(PAYMENTS),
            "quantity": quantity,
            "price": price,
            "discount_pct": discount,
            "revenue": revenue,
            "sale_date": sale_date.date(),
            "year": sale_date.year,
            "month": sale_date.month,
            "day": sale_date.day
        })

    return pd.DataFrame(data)

if __name__ == "__main__":
    logger.info("Starting sales_fact data generation")

    df = generate_data(rows=10000)
    df.to_csv("data/sales_fact_data.csv", index=False)

    logger.info(f"Generated sales_fact_data.csv with {len(df)} rows")
