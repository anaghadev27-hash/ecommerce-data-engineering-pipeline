-- 1. Total revenue
SELECT SUM(total_amount) AS total_revenue
FROM orders;

-- 2. Revenue by product
SELECT
    product,
    SUM(total_amount) AS product_revenue
FROM orders
GROUP BY product
ORDER BY product_revenue DESC;

-- 3. Revenue by category
SELECT
    category,
    SUM(total_amount) AS category_revenue
FROM orders
GROUP BY category
ORDER BY category_revenue DESC;

-- 4. Total orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM orders;

-- 5. Revenue by customer
SELECT
    customer_id,
    SUM(total_amount) AS customer_revenue
FROM orders
GROUP BY customer_id
ORDER BY customer_revenue DESC;
