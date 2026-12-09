"""Load cleaned retail CSV data into a PostgreSQL star-schema warehouse."""
from pathlib import Path
import pandas as pd
from sqlalchemy import text

from src.config import ROOT_DIR, get_engine
from src.transform import clean_orders, validate_references

RAW_DIR = ROOT_DIR / "data" / "raw"
SCHEMA_FILE = ROOT_DIR / "sql" / "schema.sql"


def read_sources():
    required = ["customers.csv", "products.csv", "order_items.csv"]
    missing = [name for name in required if not (RAW_DIR / name).exists()]
    if missing:
        raise FileNotFoundError(
            f"Missing source files: {missing}. Run 'python -m src.generate_sample_data' first."
        )
    customers = pd.read_csv(RAW_DIR / "customers.csv")
    products = pd.read_csv(RAW_DIR / "products.csv")
    orders = pd.read_csv(RAW_DIR / "order_items.csv")
    return customers, products, orders


def create_schema(connection):
    # The schema file contains individual CREATE statements.
    for statement in SCHEMA_FILE.read_text(encoding="utf-8").split(";"):
        if statement.strip():
            connection.execute(text(statement))


def load_dimensions(connection, customers, products, orders):
    for row in customers.to_dict(orient="records"):
        connection.execute(text("""
            INSERT INTO dim_customer (customer_id, customer_name, city, state)
            VALUES (:customer_id, :customer_name, :city, :state)
            ON CONFLICT (customer_id) DO UPDATE SET
              customer_name = EXCLUDED.customer_name,
              city = EXCLUDED.city,
              state = EXCLUDED.state
        """), row)

    for row in products.to_dict(orient="records"):
        connection.execute(text("""
            INSERT INTO dim_product (product_id, product_name, category, unit_price)
            VALUES (:product_id, :product_name, :category, :unit_price)
            ON CONFLICT (product_id) DO UPDATE SET
              product_name = EXCLUDED.product_name,
              category = EXCLUDED.category,
              unit_price = EXCLUDED.unit_price
        """), row)

    unique_dates = sorted(set(orders["order_date"]))
    for day in unique_dates:
        date_key = int(day.strftime("%Y%m%d"))
        connection.execute(text("""
            INSERT INTO dim_date (date_key, full_date, year, quarter, month, month_name)
            VALUES (:date_key, :full_date, :year, :quarter, :month, :month_name)
            ON CONFLICT (date_key) DO NOTHING
        """), {
            "date_key": date_key, "full_date": day, "year": day.year,
            "quarter": (day.month - 1) // 3 + 1, "month": day.month,
            "month_name": day.strftime("%B")
        })


def load_facts(connection, orders):
    for row in orders.to_dict(orient="records"):
        date_key = int(row["order_date"].strftime("%Y%m%d"))
        params = {
            "order_id": row["order_id"], "order_line": int(row["order_line"]),
            "date_key": date_key, "customer_id": row["customer_id"],
            "product_id": row["product_id"], "quantity": int(row["quantity"]),
            "unit_price": float(row["unit_price"]),
            "discount_pct": float(row["discount_pct"]),
            "net_sales": float(row["net_sales"]),
        }
        connection.execute(text("""
            INSERT INTO fact_sales
              (order_id, order_line, date_key, customer_key, product_key,
               quantity, unit_price, discount_pct, net_sales)
            SELECT :order_id, :order_line, :date_key, c.customer_key, p.product_key,
                   :quantity, :unit_price, :discount_pct, :net_sales
            FROM dim_customer c, dim_product p
            WHERE c.customer_id = :customer_id AND p.product_id = :product_id
            ON CONFLICT (order_id, order_line) DO UPDATE SET
              date_key = EXCLUDED.date_key,
              customer_key = EXCLUDED.customer_key,
              product_key = EXCLUDED.product_key,
              quantity = EXCLUDED.quantity,
              unit_price = EXCLUDED.unit_price,
              discount_pct = EXCLUDED.discount_pct,
              net_sales = EXCLUDED.net_sales
        """), params)


def run_pipeline():
    customers, products, raw_orders = read_sources()
    orders = clean_orders(raw_orders)
    orders = validate_references(orders, customers, products)

    if orders.empty:
        raise ValueError("No valid order lines remain after data-quality checks.")

    engine = get_engine()
    with engine.begin() as connection:
        create_schema(connection)
        load_dimensions(connection, customers, products, orders)
        load_facts(connection, orders)

    print("ETL completed successfully.")
    print(f"Customers: {len(customers)} | Products: {len(products)} | Valid order lines: {len(orders)}")


if __name__ == "__main__":
    run_pipeline()
