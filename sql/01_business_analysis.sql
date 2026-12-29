
-- =====================================================
-- PROJECT B: SQL ANALYSIS
-- Dataset: Brazilian E-Commerce Public Dataset by Olist
-- Database: olist_ecommerce
-- Purpose: Business analysis using SQL
-- =====================================================

USE olist_ecommerce;


-- =====================================================
-- BUSINESS QUESTION 01
-- How many orders are placed each month?
-- Purpose: Analyze monthly order trends.
-- =====================================================

SELECT
    DATE_FORMAT(order_purchase_timestamp, '%Y-%m') AS order_month,
    COUNT(order_id) AS total_orders
FROM orders
GROUP BY DATE_FORMAT(order_purchase_timestamp, '%Y-%m')
ORDER BY order_month;

-- =====================================================
-- BUSINESS QUESTION 02
-- What is the distribution of order statuses?
-- Purpose: Understand the overall order status composition.
-- =====================================================

SELECT
    order_status,
    COUNT(*) AS total_orders,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders),
        2
    ) AS percentage
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;


-- =====================================================
-- BUSINESS QUESTION 03
-- How much revenue and freight are generated monthly?
-- Purpose: Analyze monthly product revenue and freight.
-- =====================================================

SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS order_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_product_revenue,
    ROUND(SUM(oi.freight_value), 2) AS total_freight
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
ORDER BY order_month;


-- =====================================================
-- BUSINESS QUESTION 04
-- What is the average order value each month?
-- Purpose: Analyze monthly average order value (AOV).
-- =====================================================

SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS order_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.price) / COUNT(DISTINCT o.order_id), 2)
        AS average_order_value
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
ORDER BY order_month;


-- =====================================================
-- BUSINESS QUESTION 05
-- Which product categories generate the highest revenue?
-- Purpose: Identify the top 10 product categories by revenue.
-- =====================================================

SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name
    ) AS product_category,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE p.product_category_name IS NOT NULL
GROUP BY
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name
    )
ORDER BY total_revenue DESC
LIMIT 10;


-- =====================================================
-- BUSINESS QUESTION 06
-- Which customer states generate the highest revenue?
-- Purpose: Identify the top 10 states by product revenue.
-- =====================================================

SELECT
    c.customer_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_state
ORDER BY total_revenue DESC
LIMIT 10;


-- =====================================================
-- BUSINESS QUESTION 07
-- Which customer states have the longest delivery time?
-- Purpose: Analyze average delivery duration by state.
-- =====================================================

SELECT
    c.customer_state,
    COUNT(DISTINCT o.order_id) AS total_delivered_orders,
    ROUND(
        AVG(
            DATEDIFF(
                o.order_delivered_customer_date,
                o.order_purchase_timestamp
            )
        ), 2
    ) AS average_delivery_days
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_delivered_customer_date >= o.order_purchase_timestamp
GROUP BY c.customer_state
ORDER BY average_delivery_days DESC;


-- =====================================================
-- BUSINESS QUESTION 08
-- How many orders are delivered on time versus late?
-- Purpose: Evaluate delivery punctuality.
-- =====================================================

SELECT
    COUNT(*) AS total_delivered_orders,

    SUM(
        order_delivered_customer_date
        <= order_estimated_delivery_date
    ) AS on_time_orders,

    SUM(
        order_delivered_customer_date
        > order_estimated_delivery_date
    ) AS late_orders,

    ROUND(
        SUM(
            order_delivered_customer_date
            <= order_estimated_delivery_date
        ) * 100.0 / COUNT(*),
        2
    ) AS on_time_percentage,

    ROUND(
        SUM(
            order_delivered_customer_date
            > order_estimated_delivery_date
        ) * 100.0 / COUNT(*),
        2
    ) AS late_percentage

FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL;

