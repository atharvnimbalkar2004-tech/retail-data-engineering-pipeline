-- Top 10 products by net sales
SELECT p.product_name, p.category,
       SUM(f.quantity) AS units_sold,
       ROUND(SUM(f.net_sales), 2) AS revenue
FROM fact_sales f
JOIN dim_product p ON p.product_key = f.product_key
GROUP BY p.product_key, p.product_name, p.category
ORDER BY revenue DESC
LIMIT 10;
