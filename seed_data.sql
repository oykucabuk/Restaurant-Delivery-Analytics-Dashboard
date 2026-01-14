PRAGMA foreign_keys = OFF;

DELETE FROM PRESTAURANT;
DELETE FROM PDRIVERS;
DELETE FROM PCUSTOMER;
DELETE FROM PCUSTOMERLOCATION;
DELETE FROM PORDER;
DELETE FROM PRATINGS;
DELETE FROM PMENUITEMS;
DELETE FROM PRESTMENU;
DELETE FROM PORDITEM;

PRAGMA foreign_keys = ON;

-- RESTAURANTS
INSERT INTO PRESTAURANT VALUES
(1, 'PizzaHub', '416-111-1111', 'King St', 'Toronto', 'ON', 'M5H1A1', 'John Smith'),
(2, 'SushiBox', '416-222-2222', 'Queen St', 'Toronto', 'ON', 'M5V2B2', 'Akira Tanaka');

-- DRIVERS
INSERT INTO PDRIVERS VALUES
(101, 'Alex', 'Brown', '416-333-4444', 'ABC1234', 1),
(102, 'Maya', 'Lee',   '416-555-6666', 'XYZ9876', 1),
(103, 'Ivan', 'Koch',  '416-777-8888', 'GHJ4567', 2);

-- CUSTOMERS
INSERT INTO PCUSTOMER VALUES
(501, 'Emily', 'Stone', '647-111-2222', 'emily@example.com', 5),
(502, 'Mark',  'Hill',  '647-333-4444', 'mark@example.com', 3),
(503, 'Sara',  'Khan',  '647-555-6666', 'sara@example.com', 7);

-- CUSTOMER LOCATIONS
INSERT INTO PCUSTOMERLOCATION VALUES
(9001, 'Bloor St', 'Toronto', 'ON', 'M5S2X2', 1, 501),
(9002, 'Dundas St', 'Toronto', 'ON', 'M5G2C3', 1, 502),
(9003, 'Spadina Ave', 'Toronto', 'ON', 'M5T1A1', 2, 503);

-- MENU ITEMS
INSERT INTO PMENUITEMS VALUES
(201, 'Pepperoni Pizza', 18, 'Large 14 inch'),
(202, 'Veggie Pizza',    16, 'Large 14 inch'),
(203, 'Sushi Combo A',   22, '8 pcs'),
(204, 'Sushi Combo B',   25, '12 pcs');

-- RESTAURANT MENU MAP
INSERT INTO PRESTMENU VALUES
(201, 1),
(202, 1),
(203, 2),
(204, 2);

-- ORDERS
INSERT INTO PORDER VALUES
(3001, '2024-12-05', 12, 2, 36, 9001, 101),
(3002, '2024-12-05', 14, 1, 18, 9002, 102),
(3003, '2024-12-05', 15, 3, 54, 9003, 103),
(3004, '2024-12-05', 17, 1, 22, 9003, 103);

-- ORDER ITEMS
INSERT INTO PORDITEM VALUES
(201, 3001),
(201, 3001),
(202, 3002),
(203, 3003),
(203, 3003),
(203, 3003),
(204, 3004);

-- RATINGS
INSERT INTO PRATINGS VALUES
(7001, 'Great delivery!', 5, 3001),
(7002, 'Fast and hot!',   4, 3002),
(7003, 'Fresh sushi!',    5, 3003),
(7004, 'Good quality.',   4, 3004);
