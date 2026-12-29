-- Databricks notebook source
CREATE SCHEMA IF NOT EXISTS workspace.food_silver;

-- COMMAND ----------

CREATE TABLE IF NOT EXISTS workspace.food_silver.orders AS
SELECT * FROM workspace.food_bronze.orders WHERE 1 = 0;

-- COMMAND ----------

MERGE INTO workspace.food_silver.orders AS t
USING (
  SELECT * FROM workspace.food_bronze.orders
  QUALIFY ROW_NUMBER() OVER (
    PARTITION BY order_id ORDER BY updated_at DESC, ingested_at DESC
  ) = 1
) AS s
ON t.order_id = s.order_id
WHEN MATCHED AND s.updated_at > t.updated_at THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;

-- COMMAND ----------

SELECT COUNT(*) AS total_rows, COUNT(DISTINCT order_id) AS unique_orders
FROM workspace.food_silver.orders;