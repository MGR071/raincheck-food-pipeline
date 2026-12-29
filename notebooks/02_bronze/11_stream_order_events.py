# Databricks notebook source
base = "/Volumes/workspace/food_bronze/landing"
table = "workspace.food_bronze.order_events"

(spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", f"{base}/_schema/order_events")
    .load(f"{base}/order_events")
    .writeStream
    .option("checkpointLocation", f"{base}/_checkpoint/order_events")
    .trigger(availableNow=True)   # process what's new, then stop
    .toTable(table)
    .awaitTermination())

print(spark.table(table).count())