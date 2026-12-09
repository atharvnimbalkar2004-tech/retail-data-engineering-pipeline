# Power BI dashboard guide

Connect Power BI Desktop to PostgreSQL:
- Server: `localhost`
- Port: `5432`
- Database: `retail_dw`
- Schema: `public`

Load `fact_sales`, `dim_date`, `dim_customer`, and `dim_product`. Create or verify one-to-many relationships from each dimension primary key to the corresponding fact foreign key.

Suggested report pages:

## Executive overview
- Card: Total Revenue
- Card: Total Orders
- Card: Units Sold
- Line chart: Revenue by month
- Bar chart: Revenue by product category

## Product performance
- Bar chart: Top 10 products by revenue
- Table: Product, category, units sold, revenue

## Customer analysis
- Bar chart: Revenue by city
- Table: Customer, total orders, lifetime revenue

Suggested DAX measures:

```DAX
Total Revenue = SUM(fact_sales[net_sales])
Units Sold = SUM(fact_sales[quantity])
Total Orders = DISTINCTCOUNT(fact_sales[order_id])
Average Order Value = DIVIDE([Total Revenue], [Total Orders])
```

Use the SQL queries in `sql/analytics/` to validate the report totals.
