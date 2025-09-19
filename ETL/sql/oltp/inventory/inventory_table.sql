CREATE TABLE IF NOT EXISTS product(
product_id VARCHAR(16) PRIMARY KEY,
title VARCHAR(64),
designation
vintage
variety VARCHAR(32),
winery_id VARCHAR(64) FOREIGN KEY ON (winery.winery_id),
country VARCHAR(32),
province VARCHAR,
region_1 VARCHAR(32),
region_2 VARCHAR(32),
price DOUBLE
);


CREATE TABLE IF NOT EXISTS winery(
winery_id VARCHAR(8) PRIMARY KEY,
winery_name VARCHAR(64),
country VARCHAR(32)
);


CREATE TABLE IF NOT EXISTS inventory_order(
order_id VARCHAR(16),
order_date DATE

);


CREATE TABLE IF NOT EXISTS purchase_product(
order_id VARCHAR(16)
product_id VARCHAR(16)
quantity INTEGER;
total DOUBLE
);


