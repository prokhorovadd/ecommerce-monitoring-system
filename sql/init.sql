CREATE DATABASE IF NOT EXISTS ecommerce;

USE ecommerce;

CREATE TABLE IF NOT EXISTS events
(
    event_time   DateTime,
    event_type   String,
    event_id     UUID,
    user_id      String,
    session_id   String,
    product_id   String,
    price        Float64,
    device       String,
    region       String
)
ENGINE = MergeTree
ORDER BY (event_time, event_type);
