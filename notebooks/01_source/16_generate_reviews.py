# Databricks notebook source
import random
random.seed(11)

texts = ["Food was hot and tasty, loved it",
         "Delivery was very late and the food was cold",
         "Okay, nothing special",
         "Great taste but the packaging was leaking",
         "Wrong item delivered, very disappointed",
         "Quick delivery, will order again"]

ids = [r.order_id for r in spark.sql("""
    SELECT order_id FROM workspace.food_source.orders
    WHERE status = 'delivered' ORDER BY order_id""").collect()]

rows = [(i, random.choice(texts)) for i in random.sample(ids, 50)]

(spark.createDataFrame(rows, "order_id BIGINT, review_text STRING")
    .write.mode("overwrite")
    .saveAsTable("workspace.food_bronze.reviews"))

# COMMAND ----------

display(spark.table("workspace.food_bronze.reviews"))