# Warehouse data model

## Fact-table grain
One row in `fact_sales` represents one product line within one customer order. The composite business key is `(order_id, order_line)`.

## Star schema

```text
                 dim_customer
                 customer_key
                      |
                      |
dim_date -------- fact_sales -------- dim_product
date_key          date_key             product_key
                  customer_key
                  product_key
                  order_id
                  order_line
                  quantity
                  unit_price
                  discount_pct
                  net_sales
```

## Dimensions
- **dim_customer**: one record per source customer. The generated `customer_key` is the warehouse surrogate key; `customer_id` is the source business key.
- **dim_product**: one record per source product. Stores category and list price.
- **dim_date**: one record per calendar date present in source order lines. `date_key` uses YYYYMMDD format.

## Fact
- **fact_sales**: additive measures are quantity and net_sales. Unit price and discount are retained for further analysis.
- `net_sales = quantity × unit_price × (1 − discount_pct / 100)`.

## Data-quality rules
1. Required fields must be present.
2. Dates and numeric fields must parse successfully.
3. Quantity and order-line number must be positive.
4. Unit price must be non-negative.
5. Discount must be between 0 and 100.
6. Duplicate order-line business keys are reduced to one row.
7. Rows with unknown customer or product IDs are excluded before loading.
