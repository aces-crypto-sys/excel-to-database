-- Check orders without a valid customer
SELECT *
FROM orders
WHERE customer_id NOT IN (
    SELECT customer_id
    FROM customers
);

-- Check orders with invalid statuses
SELECT *
FROM orders
WHERE status_id NOT IN (
    SELECT status_id
    FROM status
);

-- Check invalid number of persons
SELECT *
FROM orders
WHERE persons <= 0;

-- Check negative amounts
SELECT *
FROM orders
WHERE amount < 0;

-- Check duplicate emails
SELECT email, COUNT(*)
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;