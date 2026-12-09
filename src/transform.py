"""Pure transformation and data-quality functions."""
import pandas as pd

REQUIRED_ORDER_COLUMNS = {
    "order_id", "order_line", "order_date", "customer_id",
    "product_id", "quantity", "unit_price", "discount_pct",
}


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED_ORDER_COLUMNS - set(orders.columns)
    if missing:
        raise ValueError(f"Orders file is missing required columns: {sorted(missing)}")

    result = orders.copy()
    result["order_date"] = pd.to_datetime(result["order_date"], errors="coerce").dt.date
    numeric_columns = ["order_line", "quantity", "unit_price", "discount_pct"]
    for column in numeric_columns:
        result[column] = pd.to_numeric(result[column], errors="coerce")

    result = result.dropna(subset=list(REQUIRED_ORDER_COLUMNS))
    result = result[
        (result["quantity"] > 0)
        & (result["unit_price"] >= 0)
        & result["discount_pct"].between(0, 100)
        & (result["order_line"] > 0)
    ]
    result = result.drop_duplicates(subset=["order_id", "order_line"], keep="last")
    result["net_sales"] = (
        result["quantity"] * result["unit_price"] * (1 - result["discount_pct"] / 100)
    ).round(2)
    return result.reset_index(drop=True)


def validate_references(orders: pd.DataFrame, customers: pd.DataFrame, products: pd.DataFrame) -> pd.DataFrame:
    """Remove order lines whose customer or product key is absent from its dimension source."""
    valid_customers = set(customers["customer_id"].dropna())
    valid_products = set(products["product_id"].dropna())
    return orders[
        orders["customer_id"].isin(valid_customers)
        & orders["product_id"].isin(valid_products)
    ].copy()
