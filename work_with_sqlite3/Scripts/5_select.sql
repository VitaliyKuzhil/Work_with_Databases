
-- SELECT
-- SELECT * FROM orders

-- SELECT name_product, price_product FROM products


-- WHERE
-- SELECT name_product, description_product FROM products WHERE price_product > 1500

-- SELECT * FROM orders WHERE name_customer = 'Allo'


-- LIKE
-- SELECT * FROM orders WHERE name_customer LIKE 'MTA'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE 'one%'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE '%one%'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE '_ne%'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE 's%_%_%'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE '_am%26%'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE 'i%o'

-- SELECT name_product, price_product FROM products WHERE name_product LIKE '%17____'


-- AND & OR operators
-- SELECT name_worker, age, position FROM workers WHERE age < 30 AND position = 'Cleaner' 

-- SELECT name_worker, age, position FROM workers WHERE age < 30 OR position LIKE 'Cleaner'


-- LIMIT
-- SELECT name_worker, age, position FROM workers WHERE age > 30 AND position LIKE 'Saler' LIMIT 2


-- ORDER BY
-- SELECT name_worker, age, position FROM workers WHERE position LIKE 'Saler' OR position LIKE 'Cleaner' ORDER BY age DESC 

-- SELECT name_worker, age, position FROM workers WHERE position LIKE 'Saler' OR position LIKE 'Cleaner' ORDER BY name_worker ASC


-- Aggregete function
-- SELECT SUM(price_product) AS all_products_cost FROM products
-- SELECT MAX(age) AS oldest, MIN(age) AS youngest FROM workers
-- SELECT COUNT(id_order) AS all_orders FROM orders
-- SELECT AVG(salary) AS avarege_salary FROM workers
-- SELECT SUM(product) AS sale_products FROM orders

-- GROUP BY
-- SELECT position, COUNT(name_worker) AS workers_on_position FROM workers GROUP BY position ORDER BY workers_on_position DESC

-- HAVING
-- SELECT position, COUNT(name_worker) AS workers_on_position FROM workers GROUP BY position  HAVING workers_on_position > 1 ORDER BY workers_on_position DESC

-- DISTINCT
-- SELECT DISTINCT position FROM workers ORDER BY position ASC


-- SUBQUERIES AND UNION
-- SELECT name_customer FROM orders WHERE product IN (SELECT id_product FROM products)

-- UNION
-- SELECT DISTINCT name_customer AS clients FROM orders UNION ALL SELECT name_worker FROM workers


-- JOIN
-- SELECT o.name_customer, SUM(p.price_product * o.amount) AS must_pay
-- FROM orders AS o, products AS p WHERE o.product = p.id_product GROUP BY o.name_customer  

-- INNER JOIN
-- SELECT o.name_customer, SUM(p.price_product * o.amount) AS must_pay 
-- FROM orders AS o JOIN products AS p ON o.product = p.id_product 
-- GROUP BY o.name_customer ORDER BY must_pay DESC

-- SELECT o.name_customer, p.name_product, o.amount, p.price_product * o.amount AS must_pay
-- FROM orders AS o JOIN products AS p ON o.product = p.id_product ORDER BY o.name_customer

-- SELECT p.name_product, SUM(o.amount) AS must_to_pack FROM orders AS o
-- JOIN products AS p ON p.id_product = o.product 
-- GROUP BY p.name_product ORDER BY must_to_pack DESC







