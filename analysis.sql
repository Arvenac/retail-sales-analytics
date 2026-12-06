
-- 1. Overall business performance

SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        100.0 * SUM(profit) / SUM(revenue), 2
    ) AS profit_margin_pct,
    ROUND(
        100.0 * AVG(late_shipment), 2
    ) AS late_shipment_rate_pct
FROM fact_orders;


-- 2. Revenue by product category

SELECT
    p.category,
    ROUND(SUM(o.revenue), 2) AS total_revenue
FROM fact_orders AS o
JOIN dim_products AS p
    ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;


-- 3. Revenue and profit by region

SELECT
    c.region,
    COUNT(*) AS total_orders,
    ROUND(SUM(o.revenue), 2) AS total_revenue,
    ROUND(SUM(o.profit), 2) AS total_profit
FROM fact_orders AS o
JOIN dim_customers AS c
    ON o.customer_id = c.customer_id
GROUP BY c.region
ORDER BY total_revenue DESC;


-- 4. Shipping performance by method

SELECT
    shipping_method,
    COUNT(*) AS total_orders,
    COUNT(late_shipment) AS known_shipments,
    SUM(late_shipment) AS late_shipments,
    ROUND(
        100.0 * AVG(late_shipment), 2
    ) AS late_shipment_rate_pct
FROM fact_orders
GROUP BY shipping_method;


-- 5. Monthly sales trends

SELECT
    SUBSTR(order_date, 1, 7) AS sales_month,
    COUNT(*) AS total_orders,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM fact_orders
GROUP BY sales_month
ORDER BY sales_month ASC;
