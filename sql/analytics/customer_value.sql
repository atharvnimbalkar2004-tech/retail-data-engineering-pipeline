-- Customer value by customer and city
SELECT c.customer_id, c.customer_name, c.city, c.state,
       COUNT(DISTINCT f.order_id) AS total_orders,
       ROUND(SUM(f.net_sales), 2) AS lifetime_revenue
FROM fact_sales f
JOIN dim_customer c ON c.customer_key = f.customer_key
GROUP BY c.customer_key, c.customer_id, c.customer_name, c.city, c.state
ORDER BY lifetime_revenue DESC;
