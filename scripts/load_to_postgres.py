import time
import pandas as pd
from sqlalchemy import create_engine, text

from logger import get_logger

logger = get_logger("load_to_postgres")

CSV_PATH = "data/sales_fact_data.csv"
TABLE_NAME = "sales_fact"

DB_URI = "postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/retail_sales_db"

def load_sales_fact():
    start_time = time.time()

    try:
        # 1️⃣ Start
        logger.info("Starting load for sales_fact")

        # 2️⃣ Read CSV
        df = pd.read_csv(CSV_PATH)
        logger.info(f"Read {len(df)} rows from CSV")

        # 3️⃣ Connect to DB
        engine = create_engine(DB_URI)
        logger.info("Connected to PostgreSQL")

        # 4️⃣ Insert rows
        rows_inserted = 0
        insert_sql = text("""
            INSERT INTO sales_fact (
                transaction_id, product_id, category, brand,
                store_location, customer_type, payment_method,
                quantity, price, discount_pct, revenue,
                sale_date, year, month, day
            )
            VALUES (
                :transaction_id, :product_id, :category, :brand,
                :store_location, :customer_type, :payment_method,
                :quantity, :price, :discount_pct, :revenue,
                :sale_date, :year, :month, :day
            )
            ON CONFLICT (transaction_id) DO NOTHING
        """)

        with engine.begin() as conn:
            for _, row in df.iterrows():
                result = conn.execute(insert_sql, row.to_dict())
                rows_inserted += result.rowcount

        logger.info(f"Inserted {rows_inserted} rows into sales_fact")

        # 5️⃣ Finish
        duration = round(time.time() - start_time, 2)
        logger.info(f"Load completed successfully in {duration} seconds")

    except Exception:
        logger.exception("Load failed")
        raise

if __name__ == "__main__":
    load_sales_fact()
