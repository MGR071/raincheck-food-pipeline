-- Databricks notebook source
CREATE SCHEMA IF NOT EXISTS workspace.food_source;

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS workspace.food_source.customers (
  customer_id BIGINT,
  name        STRING,
  city        STRING,
  created_at  TIMESTAMP
);

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS workspace.food_source.restaurants (
  restaurant_id BIGINT,
  name          STRING,
  city          STRING
);

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS workspace.food_source.menu_items (
  item_id       BIGINT,
  restaurant_id BIGINT,
  name          STRING,
  price         DECIMAL(10,2)
);

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS workspace.food_source.orders (
  order_id      BIGINT,
  customer_id   BIGINT,
  restaurant_id BIGINT,
  status        STRING,
  created_at    TIMESTAMP,
  updated_at    TIMESTAMP
);

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS workspace.food_source.order_items (
  order_id   BIGINT,
  item_id    BIGINT,
  quantity   INT,
  unit_price DECIMAL(10,2)
);

-- COMMAND ----------

SHOW TABLES IN workspace.food_source;

-- COMMAND ----------

