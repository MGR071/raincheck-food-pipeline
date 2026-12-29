# Databricks notebook source
# MAGIC %md
# MAGIC Create an empty Bronze table

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.food_bronze.orders AS
# MAGIC SELECT *, current_timestamp() AS ingested_at
# MAGIC FROM workspace.food_source.orders
# MAGIC WHERE 1 = 0;

# COMMAND ----------

# MAGIC %md
# MAGIC Load only new or changed rows

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.food_bronze.orders
# MAGIC SELECT *, current_timestamp()
# MAGIC FROM workspace.food_source.orders
# MAGIC WHERE updated_at > (
# MAGIC   SELECT COALESCE(MAX(updated_at), TIMESTAMP '1900-01-01')
# MAGIC   FROM workspace.food_bronze.orders
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC Change one order, then run cell 2 again

# COMMAND ----------

# MAGIC %sql
# MAGIC UPDATE workspace.food_source.orders
# MAGIC SET status = 'cancelled', updated_at = current_timestamp()
# MAGIC WHERE order_id = 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, status, updated_at, ingested_at
# MAGIC FROM workspace.food_bronze.orders
# MAGIC WHERE order_id = 1
# MAGIC ORDER BY updated_at;