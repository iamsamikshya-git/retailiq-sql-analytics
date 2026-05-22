--Total revenue overview
SELECT 
    COUNT(DISTINCT o.order_id)                        AS total_orders,
    COUNT(DISTINCT o.customer_id)                     AS total_customers,
    COUNT(DISTINCT oi.product_id)                     AS total_products_sold,
    ROUND(SUM(p.amount), 2)                           AS total_revenue,
    ROUND(AVG(o.total_amount), 2)                     AS avg_order_value,
    ROUND(SUM(p.amount) / COUNT(DISTINCT o.order_id), 2) AS revenue_per_order
FROM orders o
JOIN payments p  ON o.order_id  = p.order_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE p.payment_status = 'completed';



--monthly revenue trends
SELECT 
    DATE_FORMAT(o.order_date, '%Y-%m')        AS month,
    COUNT(DISTINCT o.order_id)                AS total_orders,
    ROUND(SUM(p.amount), 2)                   AS monthly_revenue,
    ROUND(AVG(o.total_amount), 2)             AS avg_order_value
FROM orders o
JOIN payments p ON o.order_id = p.order_id
WHERE p.payment_status = 'completed'
GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
ORDER BY month;

--Revenue by product category
SELECT 
    c.category_name,
    COUNT(DISTINCT oi.order_id)               AS total_orders,
    SUM(oi.quantity)                          AS units_sold,
    ROUND(SUM(oi.subtotal), 2)                AS total_revenue,
    ROUND(SUM(oi.subtotal) * 100.0 / 
        SUM(SUM(oi.subtotal)) OVER (), 2)     AS revenue_share_pct
FROM order_items oi
JOIN products p   ON oi.product_id  = p.product_id
JOIN categories c ON p.category_id  = c.category_id
JOIN orders o     ON oi.order_id    = o.order_id
WHERE o.status != 'cancelled'
GROUP BY c.category_name
ORDER BY total_revenue DESC;


--Top 10 best-selling products
SELECT 
    p.product_name,
    c.category_name,
    SUM(oi.quantity)                          AS units_sold,
    ROUND(SUM(oi.subtotal), 2)                AS total_revenue,
    ROUND(AVG(r.rating), 1)                   AS avg_rating,
    COUNT(DISTINCT r.review_id)               AS total_reviews
FROM order_items oi
JOIN products p   ON oi.product_id  = p.product_id
JOIN categories c ON p.category_id  = c.category_id
JOIN orders o     ON oi.order_id    = o.order_id
LEFT JOIN reviews r ON p.product_id = r.product_id
WHERE o.status != 'cancelled'
GROUP BY p.product_id, p.product_name, c.category_name
ORDER BY units_sold DESC
LIMIT 10;


--Top 10 customers by revenue
SELECT 
    CONCAT(c.first_name, ' ', c.last_name)    AS customer_name,
    c.city,
    c.state                                   AS province,
    COUNT(DISTINCT o.order_id)                AS total_orders,
    SUM(oi.quantity)                          AS items_purchased,
    ROUND(SUM(p.amount), 2)                   AS total_spent,
    ROUND(AVG(o.total_amount), 2)             AS avg_order_value,
    MIN(DATE(o.order_date))                   AS first_order,
    MAX(DATE(o.order_date))                   AS last_order
FROM customers c
JOIN orders o     ON c.customer_id = o.customer_id
JOIN payments p   ON o.order_id    = p.order_id
JOIN order_items oi ON o.order_id  = oi.order_id
WHERE p.payment_status = 'completed'
GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state
ORDER BY total_spent DESC
LIMIT 10;


--repeat vs one time buyers
WITH customer_order_count AS (
    SELECT 
        customer_id,
        COUNT(order_id) AS total_orders
    FROM orders
    WHERE status != 'cancelled'
    GROUP BY customer_id
)
SELECT 
    CASE 
        WHEN total_orders = 1 THEN 'One-Time Buyer'
        WHEN total_orders BETWEEN 2 AND 4 THEN 'Occasional Buyer'
        ELSE 'Loyal Buyer'
    END                                       AS customer_type,
    COUNT(*)                                  AS customer_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM customer_order_count
GROUP BY customer_type
ORDER BY customer_count DESC;


--moth over month revenue growth
WITH monthly_revenue AS (
    SELECT 
        DATE_FORMAT(o.order_date, '%Y-%m')    AS month,
        ROUND(SUM(p.amount), 2)               AS revenue
    FROM orders o
    JOIN payments p ON o.order_id = p.order_id
    WHERE p.payment_status = 'completed'
    GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
)
SELECT 
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month)        AS prev_month_revenue,
    ROUND(revenue - LAG(revenue) OVER (ORDER BY month), 2) AS revenue_change,
    ROUND(
        (revenue - LAG(revenue) OVER (ORDER BY month)) * 100.0 /
        LAG(revenue) OVER (ORDER BY month), 2
    )                                         AS growth_pct
FROM monthly_revenue
ORDER BY month;


--payment method analysis
SELECT 
    payment_method,
    COUNT(*)                                  AS total_transactions,
    ROUND(SUM(amount), 2)                     AS total_amount,
    ROUND(AVG(amount), 2)                     AS avg_transaction_value,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS usage_pct
FROM payments
WHERE payment_status = 'completed'
GROUP BY payment_method
ORDER BY total_transactions DESC;

--product rating analysis
SELECT 
    p.product_name,
    c.category_name,
    COUNT(r.review_id)                        AS total_reviews,
    ROUND(AVG(r.rating), 2)                   AS avg_rating,
    SUM(CASE WHEN r.rating >= 4 THEN 1 ELSE 0 END) AS positive_reviews,
    SUM(CASE WHEN r.rating <= 2 THEN 1 ELSE 0 END) AS negative_reviews,
    ROUND(
        SUM(CASE WHEN r.rating >= 4 THEN 1 ELSE 0 END) * 100.0 / COUNT(r.review_id)
    , 2)                                      AS positive_pct
FROM reviews r
JOIN products p   ON r.product_id  = p.product_id
JOIN categories c ON p.category_id = c.category_id
GROUP BY p.product_id, p.product_name, c.category_name
HAVING total_reviews >= 3
ORDER BY avg_rating DESC;

--city wise revenue report
SELECT 
    c.city,
    c.state                                   AS province,
    COUNT(DISTINCT c.customer_id)             AS total_customers,
    COUNT(DISTINCT o.order_id)                AS total_orders,
    ROUND(SUM(p.amount), 2)                   AS total_revenue,
    ROUND(AVG(o.total_amount), 2)             AS avg_order_value,
    RANK() OVER (ORDER BY SUM(p.amount) DESC) AS revenue_rank
FROM customers c
JOIN orders o   ON c.customer_id = o.customer_id
JOIN payments p ON o.order_id    = p.order_id
WHERE p.payment_status = 'completed'
GROUP BY c.city, c.state
ORDER BY total_revenue DESC;