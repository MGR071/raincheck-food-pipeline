# Databricks notebook source

keys = {
    "customers":   ["customer_id"],
    "restaurants": ["restaurant_id"],
    "menu_items":  ["item_id"],
    "order_items": ["order_id", "item_id"],
}

spark.sql("CREATE SCHEMA IF NOT EXISTS workspace.food_bronze")
spark.sql("CREATE SCHEMA IF NOT EXISTS workspace.food_silver")

for table, key in keys.items():
    # Bronze: copy as received
    (spark.table(f"workspace.food_source.{table}")
        .write.mode("overwrite")
        .saveAsTable(f"workspace.food_bronze.{table}"))

    # Silver: remove rows with missing or duplicate keys
    (spark.table(f"workspace.food_bronze.{table}")
        .dropna(subset=key)
        .dropDuplicates(key)
        .write.mode("overwrite")
        .saveAsTable(f"workspace.food_silver.{table}"))

    print(table, spark.table(f"workspace.food_silver.{table}").count())