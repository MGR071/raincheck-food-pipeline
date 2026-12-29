# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.food_gold;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.food_gold.daily_city_sales AS
# MAGIC WITH order_value AS (
# MAGIC   SELECT order_id, SUM(quantity * unit_price) AS amount
# MAGIC   FROM workspace.food_silver.order_items
# MAGIC   GROUP BY order_id
# MAGIC )
# MAGIC SELECT r.city,
# MAGIC        CAST(o.created_at AS DATE) AS order_date,
# MAGIC        w.is_rainy,
# MAGIC        COUNT(*) AS total_orders,
# MAGIC        SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled_orders,
# MAGIC        SUM(CASE WHEN o.status = 'delivered' THEN v.amount ELSE 0 END) AS revenue
# MAGIC FROM workspace.food_silver.orders o
# MAGIC JOIN workspace.food_silver.restaurants r ON o.restaurant_id = r.restaurant_id
# MAGIC JOIN order_value v ON o.order_id = v.order_id
# MAGIC JOIN workspace.food_silver.weather w
# MAGIC   ON w.city = r.city AND w.weather_date = CAST(o.created_at AS DATE)
# MAGIC GROUP BY r.city, CAST(o.created_at AS DATE), w.is_rainy;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT is_rainy,
# MAGIC        ROUND(AVG(total_orders), 1) AS avg_orders_per_city_day,
# MAGIC        ROUND(SUM(cancelled_orders) * 100.0 / SUM(total_orders), 1) AS cancel_pct
# MAGIC FROM workspace.food_gold.daily_city_sales
# MAGIC GROUP BY is_rainy;