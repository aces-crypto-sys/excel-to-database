-- order_id: 3343, 3344

UPDATE orders
SET persons = 1
WHERE order_id IN (3343, 3344);

SELECT order_id, persons
FROM orders
WHERE order_id IN (3343, 3344);