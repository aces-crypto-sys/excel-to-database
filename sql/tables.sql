CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    user_name VARCHAR(50) NOT NULL UNIQUE,
    hash_password VARCHAR(60) NOT NULL
);


CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(50) NULL
);


CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    flavor VARCHAR(100) NOT NULL,
    fillings VARCHAR(255)
);


CREATE TABLE status (
    status_id SERIAL PRIMARY KEY,
    status_name VARCHAR(20) NOT NULL UNIQUE
);


CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    order_date DATE NULL,
    amount DECIMAL(10,2) NOT NULL,
    recommended_by VARCHAR(100),
    persons INT NOT NULL,

    customer_id INT NOT NULL,
    product_id INT NOT NULL,
    status_id INT NOT NULL,

    CONSTRAINT fk_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT fk_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CONSTRAINT fk_status
        FOREIGN KEY (status_id)
        REFERENCES status(status_id)
);