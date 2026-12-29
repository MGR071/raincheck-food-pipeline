# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.food_silver.weather AS
# MAGIC WITH parsed AS (
# MAGIC   SELECT city,
# MAGIC          from_json(raw_json,
# MAGIC            'daily STRUCT<time: ARRAY<STRING>, precipitation_sum: ARRAY<DOUBLE>>'
# MAGIC          ) AS j
# MAGIC   FROM workspace.food_bronze.weather_raw
# MAGIC ),
# MAGIC exploded AS (
# MAGIC   SELECT city,
# MAGIC          explode(arrays_zip(j.daily.time, j.daily.precipitation_sum)) AS d
# MAGIC   FROM parsed
# MAGIC )
# MAGIC SELECT city,
# MAGIC        CAST(d.time AS DATE) AS weather_date,
# MAGIC        d.precipitation_sum AS rain_mm,
# MAGIC        COALESCE(d.precipitation_sum, 0) > 5 AS is_rainy
# MAGIC FROM exploded;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows,
# MAGIC        SUM(CASE WHEN is_rainy THEN 1 ELSE 0 END) AS rainy_rows
# MAGIC FROM workspace.food_silver.weather;