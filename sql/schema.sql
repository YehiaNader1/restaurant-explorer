CREATE DATABASE IF NOT EXISTS restaurant_explorer_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE restaurant_explorer_db;

CREATE TABLE IF NOT EXISTS restaurants (
    restaurant_id INT PRIMARY KEY,
    restaurant_name VARCHAR(255) NOT NULL,
    country_code INT,
    country_name VARCHAR(100),
    city VARCHAR(100),
    address TEXT,
    locality VARCHAR(255),
    locality_verbose VARCHAR(255),
    longitude DOUBLE NULL,
    latitude DOUBLE NULL,
    cuisines VARCHAR(255),
    average_cost_for_two DOUBLE NULL,
    currency VARCHAR(100),
    has_table_booking BOOLEAN,
    has_online_delivery BOOLEAN,
    is_delivering_now BOOLEAN,
    price_range INT,
    aggregate_rating DECIMAL(3, 1) NULL,
    rating_color VARCHAR(50),
    rating_text VARCHAR(50),
    votes INT
);