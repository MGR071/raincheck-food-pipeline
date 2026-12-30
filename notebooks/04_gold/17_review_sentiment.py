# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.food_silver.reviews AS
# MAGIC SELECT order_id, review_text,
# MAGIC        ai_analyze_sentiment(review_text) AS sentiment
# MAGIC FROM workspace.food_bronze.reviews;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT DISTINCT review_text, sentiment
# MAGIC FROM workspace.food_silver.reviews;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.food_gold.restaurant_sentiment AS
# MAGIC SELECT o.restaurant_id, r.sentiment, COUNT(*) AS reviews
# MAGIC FROM workspace.food_silver.reviews r
# MAGIC JOIN workspace.food_silver.orders o ON r.order_id = o.order_id
# MAGIC GROUP BY o.restaurant_id, r.sentiment;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT SUM(reviews) AS total_reviews
# MAGIC FROM workspace.food_gold.restaurant_sentiment;