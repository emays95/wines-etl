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



CREATE TABLE IF NOT EXISTS cart(
cart_id VARCHAR(8) PRIMARY KEY,
cart_date DATE
);


CREATE TABLE IF NOT EXISTS customer(
customer_id VARCHAR(8) PRIMARY KEY,
cust_age INTEGER,
zipcode VARCHAR(5),
income INTEGER
);


create TABLE IF NOT EXISTS product_cart(
cart_id VARCHAR(8),
product_id VARCHAR(16),
customer_id VARCHAR(8),
quantity INTEGER,
total FLOAT,
CONSTRAINT fk_cart
	FOREIGN KEY (cart_id)
	REFERENCES cart (cart_id)
	ON DELETE CASCADE
	ON UPDATE CASCADE,
CONSTRAINT fk_prod
	FOREIGN KEY (product_id)
	REFERENCES product (product_id)
	ON DELETE CASCADE
	ON UPDATE CASCADE,
CONSTRAINT fk_cust
	FOREIGN KEY (customer_id)
	REFERENCES customer (customer_id)
	ON DELETE CASCADE
	ON UPDATE CASCADE
);

