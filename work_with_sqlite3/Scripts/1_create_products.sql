CREATE TABLE IF NOT EXISTS products (
	id_product INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE,
	name_product TEXT NOT NULL,
	description_product TEXT,
	price_product NUMERIC
);