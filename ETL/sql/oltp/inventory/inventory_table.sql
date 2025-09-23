CREATE TABLE IF NOT EXISTS winery(
winery_id VARCHAR(8) PRIMARY KEY,
winery_name VARCHAR(64),
country VARCHAR(32)
);


CREATE TABLE IF NOT EXISTS product(
product_id VARCHAR(16) PRIMARY KEY,
title VARCHAR(64),
designation VARCHAR(64),
vintage VARCHAR(32),
variety VARCHAR(32),
winery_id VARCHAR(64) ,
country VARCHAR(32),
province VARCHAR,
region_1 VARCHAR(32),
region_2 VARCHAR(32),
price FLOAT,
CONSTRAINT fk_winery
	FOREIGN KEY (winery_id)
	REFERENCES winery (winery_id)
	ON DELETE SET NULL
	ON UPDATE CASCADE
);



CREATE TABLE IF NOT EXISTS inventory_order(
order_id VARCHAR(16) PRIMARY KEY,
order_date DATE
);


CREATE TABLE IF NOT EXISTS purchase_product(
order_id VARCHAR(16),
product_id VARCHAR(16),
quantity INTEGER,
total FLOAT,
PRIMARY KEY (order_id, product_id),
CONSTRAINT fk_order
	FOREIGN KEY (order_id)
	REFERENCES inventory_order (order_id)
	ON DELETE CASCADE
	ON UPDATE CASCADE,
CONSTRAINT fk_product
	FOREIGN KEY (product_id)
	REFERENCES product (product_id)
	ON DELETE CASCADE
	ON UPDATE CASCADE
);


