-- Executive KPIs
SELECT ROUND(SUM(revenue),2) total_revenue,
 ROUND(SUM(revenue-total_cost),2) gross_profit,
 ROUND(100.0*SUM(revenue-total_cost)/NULLIF(SUM(revenue),0),1) profit_margin_pct,
 COUNT(DISTINCT order_id) total_orders, SUM(quantity) units_sold
FROM fact_sales;

-- Monthly trend
SELECT strftime('%Y-%m',order_date) month, SUM(revenue) revenue,
 SUM(revenue-total_cost) gross_profit
FROM fact_sales GROUP BY month ORDER BY month;

-- Regional performance
SELECT region,SUM(revenue) revenue,SUM(revenue-total_cost) gross_profit
FROM fact_sales GROUP BY region ORDER BY revenue DESC;

-- Category performance
SELECT category,SUM(quantity) units_sold,SUM(revenue) revenue,
 SUM(revenue-total_cost) gross_profit
FROM fact_sales GROUP BY category ORDER BY revenue DESC;

-- Top five products
SELECT product_name,SUM(revenue) revenue FROM fact_sales
GROUP BY product_name ORDER BY revenue DESC LIMIT 5;
