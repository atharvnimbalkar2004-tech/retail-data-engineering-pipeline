-- Monthly revenue and order-line volume
SELECT d.year, d.month, d.month_name,
       ROUND(SUM(f.net_sales), 2) AS revenue,
       COUNT(DISTINCT f.order_id) AS orders,
       SUM(f.quantity) AS units_sold
FROM fact_sales f
JOIN dim_date d ON d.date_key = f.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;
