-- Run on a new, empty products table.
START TRANSACTION;
INSERT INTO products (id, name, price, quantity) VALUES (1, CONVERT(X'4c6170746f702044656c6c' USING utf8mb4), 15000000.00, 10);
INSERT INTO products (id, name, price, quantity) VALUES (2, CONVERT(X'4c6170746f702041737573' USING utf8mb4), 12000000.00, 15);
INSERT INTO products (id, name, price, quantity) VALUES (3, CONVERT(X'4368756f74204c6f676974656368' USING utf8mb4), 350000.00, 30);
INSERT INTO products (id, name, price, quantity) VALUES (4, CONVERT(X'42616e207068696d20636f' USING utf8mb4), 900000.00, 20);
INSERT INTO products (id, name, price, quantity) VALUES (5, CONVERT(X'4d616e2068696e682053616d73756e67' USING utf8mb4), 3500000.00, 8);
COMMIT;
