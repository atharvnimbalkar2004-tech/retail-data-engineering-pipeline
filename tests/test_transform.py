import pandas as pd
import pytest

from src.transform import clean_orders, validate_references


def sample_orders():
    return pd.DataFrame([
        {"order_id": "O1", "order_line": 1, "order_date": "2025-01-01",
         "customer_id": "C1", "product_id": "P1", "quantity": 2,
         "unit_price": 100, "discount_pct": 10},
        {"order_id": "O1", "order_line": 1, "order_date": "2025-01-01",
         "customer_id": "C1", "product_id": "P1", "quantity": 2,
         "unit_price": 100, "discount_pct": 10},
        {"order_id": "O2", "order_line": 1, "order_date": "not-a-date",
         "customer_id": "C1", "product_id": "P1", "quantity": 1,
         "unit_price": 50, "discount_pct": 0},
        {"order_id": "O3", "order_line": 1, "order_date": "2025-01-03",
         "customer_id": "C1", "product_id": "P1", "quantity": -1,
         "unit_price": 50, "discount_pct": 0},
    ])


def test_clean_orders_removes_invalid_and_duplicate_rows():
    result = clean_orders(sample_orders())
    assert len(result) == 1
    assert result.iloc[0]["net_sales"] == 180.0


def test_clean_orders_rejects_missing_columns():
    with pytest.raises(ValueError, match="missing required columns"):
        clean_orders(pd.DataFrame({"order_id": ["O1"]}))


def test_validate_references_filters_unknown_keys():
    orders = pd.DataFrame([
        {"customer_id": "C1", "product_id": "P1"},
        {"customer_id": "C2", "product_id": "P1"},
        {"customer_id": "C1", "product_id": "P2"},
    ])
    customers = pd.DataFrame({"customer_id": ["C1"]})
    products = pd.DataFrame({"product_id": ["P1"]})
    assert len(validate_references(orders, customers, products)) == 1
