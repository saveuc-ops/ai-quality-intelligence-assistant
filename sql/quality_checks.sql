-- Define SQL quality checks

-- 1. Identify missing required values
select
    count(*) AS missing_order_id_count
from orders
where order_id is null
    or trim(order_id) = '';


-- 2. Identify duplicate order-line identifiers
select
    order_line_id,
    count(*) as duplicate_count
from orders
group by order_line_id
having count(*) > 1;


-- 3. Identify missing customer IDs
select
    count(*) AS missing_customer_id_count
from orders
where customer_id is null
    or trim(customer_id) = '';


-- 4. Identify invalid order dates
SELECT
    order_id,
    order_date
FROM orders
WHERE order_date IS NULL
    OR TRIM(order_date) = ''
    OR DATE(order_date) IS NULL;


-- 5. Identify invalid quantities
select
    order_id,
    quantity
from orders
where quantity is null
    or trim(quantity) = ''
    or trim(quantity) GLOB '*[^0-9]*'
    or cast(quantity AS integer) <= 0;


-- 6. Identify invalid unit prices

SELECT
    order_id,
    unit_price
FROM orders
WHERE unit_price IS NULL
    OR TRIM(unit_price) = ''
    OR TRIM(unit_price) GLOB '*[^0-9.]*'
    OR TRIM(unit_price) NOT GLOB '*[0-9]*'
    OR CAST(unit_price AS REAL) < 0;


-- 7. Identify invalid order statuses
select
    order_id,
    status
from orders
where status is null
    or trim(status) = ''
    or lower(trim(status)) not in (
        'pending',
        'processing',
        'shipped',
        'delivered',
        'cancelled',
        'returned'
    );


-- 8. Identify invalid email addresses
SELECT
    order_id,
    email
FROM orders
WHERE email IS NULL
    OR TRIM(email) = ''
    OR TRIM(email) NOT LIKE '%_@_%._%';


-- 9. Identify invalid identifier formats
SELECT
    'order_line_id' AS identifier_type,
    order_line_id AS identifier_value
FROM orders
WHERE order_line_id IS NOT NULL
    AND TRIM(order_line_id) <> ''
    AND TRIM(order_line_id) NOT GLOB 'LINE[0-9][0-9][0-9][0-9]'

UNION ALL

SELECT
    'order_id',
    order_id
FROM orders
WHERE order_id IS NOT NULL
    AND TRIM(order_id) <> ''
    AND TRIM(order_id) NOT GLOB 'ORD[0-9][0-9][0-9][0-9]'

UNION ALL

SELECT
    'customer_id',
    customer_id
FROM orders
WHERE customer_id IS NOT NULL
    AND TRIM(customer_id) <> ''
    AND TRIM(customer_id) NOT GLOB 'CUST[0-9][0-9][0-9]'

UNION ALL

SELECT
    'product_id',
    product_id
FROM orders
WHERE product_id IS NOT NULL
    AND TRIM(product_id) <> ''
    AND TRIM(product_id) NOT GLOB 'PRD[0-9][0-9][0-9]';


-- 10. Identify order dates outside the approved range
SELECT
    order_id,
    order_date
FROM orders
WHERE DATE(order_date) < '2025-01-01'
    OR DATE(order_date) > '2025-12-31';