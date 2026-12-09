"""Create deterministic synthetic retail CSV source files."""
from pathlib import Path
import random
from datetime import date, timedelta
import pandas as pd

from src.config import ROOT_DIR

SEED = 42


def generate(output_dir: Path | None = None) -> None:
    random.seed(SEED)
    output_dir = output_dir or ROOT_DIR / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    customers = [
        {"customer_id": f"C{i:03}", "customer_name": name, "city": city, "state": state}
        for i, (name, city, state) in enumerate([
            ("Aarav Shah", "Pune", "Maharashtra"),
            ("Meera Iyer", "Mumbai", "Maharashtra"),
            ("Kabir Rao", "Bengaluru", "Karnataka"),
            ("Anaya Patil", "Nashik", "Maharashtra"),
            ("Rohan Das", "Hyderabad", "Telangana"),
            ("Sara Khan", "Delhi", "Delhi"),
            ("Ishaan Joshi", "Nagpur", "Maharashtra"),
            ("Diya Nair", "Kochi", "Kerala"),
        ], start=1)
    ]
    products = [
        {"product_id": "P001", "product_name": "Wireless Mouse", "category": "Electronics", "unit_price": 799.0},
        {"product_id": "P002", "product_name": "USB-C Hub", "category": "Electronics", "unit_price": 1499.0},
        {"product_id": "P003", "product_name": "Notebook Set", "category": "Stationery", "unit_price": 249.0},
        {"product_id": "P004", "product_name": "Desk Lamp", "category": "Home", "unit_price": 999.0},
        {"product_id": "P005", "product_name": "Water Bottle", "category": "Lifestyle", "unit_price": 399.0},
        {"product_id": "P006", "product_name": "Laptop Stand", "category": "Accessories", "unit_price": 1199.0},
    ]

    rows = []
    start = date(2025, 1, 1)
    for order_no in range(1, 251):
        order_date = start + timedelta(days=random.randrange(365))
        customer = random.choice(customers)
        for line_no, product in enumerate(random.sample(products, k=random.randint(1, 3)), start=1):
            rows.append({
                "order_id": f"O{order_no:04}",
                "order_line": line_no,
                "order_date": order_date.isoformat(),
                "customer_id": customer["customer_id"],
                "product_id": product["product_id"],
                "quantity": random.randint(1, 4),
                "unit_price": product["unit_price"],
                "discount_pct": random.choice([0, 0, 0, 5, 10, 15]),
            })

    pd.DataFrame(customers).to_csv(output_dir / "customers.csv", index=False)
    pd.DataFrame(products).to_csv(output_dir / "products.csv", index=False)
    pd.DataFrame(rows).to_csv(output_dir / "order_items.csv", index=False)
    print(f"Generated {len(customers)} customers, {len(products)} products and {len(rows)} order lines in {output_dir}")


if __name__ == "__main__":
    generate()
