-- Glam Hub – Salon & Parlour Management Software Project
-- Phase 1 Week 1 & Week 2: Basic Reporting Queries

-- 1. Total bookings by month
SELECT
    DATE_TRUNC('month', appointment_date) AS booking_month,
    COUNT(appointment_id) AS total_bookings
FROM appointments
GROUP BY DATE_TRUNC('month', appointment_date)
ORDER BY booking_month;

-- 2. Completed appointment rate
SELECT
    COUNT(CASE WHEN appointment_status = 'Completed' THEN 1 END) * 100.0
        / COUNT(*) AS completed_appointment_rate
FROM appointments;

-- 3. Revenue by service
SELECT
    a.service_id,
    SUM(b.final_amount) AS total_revenue
FROM appointments a
JOIN billing b
    ON a.appointment_id = b.appointment_id
WHERE a.appointment_status = 'Completed'
GROUP BY a.service_id
ORDER BY total_revenue DESC;

-- 4. Returning customer count
SELECT
    customer_id,
    COUNT(appointment_id) AS appointment_count
FROM appointments
GROUP BY customer_id
HAVING COUNT(appointment_id) > 1;

-- 5. Inventory products below reorder level
SELECT
    product_id,
    product_name,
    closing_stock,
    reorder_level
FROM products_inventory
WHERE closing_stock <= reorder_level;
