-- Total orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- Total revenue
SELECT SUM(payment_value) AS total_revenue
FROM payments;

-- Orders by status
SELECT order_status, COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

-- Monthly revenue
SELECT substr(o.order_purchase_timestamp, 1, 7) AS month,
       SUM(p.payment_value) AS revenue
FROM orders o
JOIN payments p ON o.order_id = p.order_id
GROUP BY month
ORDER BY month;