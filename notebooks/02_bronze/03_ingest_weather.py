# Databricks notebook source
import requests
from datetime import datetime

cities = {
    "Chennai": (13.08, 80.27), "Bengaluru": (12.97, 77.59),
    "Mumbai": (19.08, 72.88), "Delhi": (28.61, 77.21),
    "Hyderabad": (17.39, 78.49), "Kolkata": (22.57, 88.36),
}

rows = []
for city, (lat, lon) in cities.items():
    response = requests.get(
        "https://archive-api.open-meteo.com/v1/archive",
        params={
            "latitude": lat, "longitude": lon,
            "start_date": "2026-07-01", "end_date": "2026-09-30",
            "daily": "precipitation_sum", "timezone": "Asia/Kolkata",
        },
        timeout=30,
    )
    response.raise_for_status()  # stop if the call failed
    rows.append((city, response.text, datetime.now()))

spark.sql("CREATE SCHEMA IF NOT EXISTS workspace.food_bronze")
(spark.createDataFrame(rows, "city STRING, raw_json STRING, ingested_at TIMESTAMP")
    .write.mode("overwrite")
    .saveAsTable("workspace.food_bronze.weather_raw"))

display(spark.table("workspace.food_bronze.weather_raw"))