# Databricks notebook source
import json, random
from datetime import datetime, timedelta

random.seed(7)
src = "workspace.food_source"

customers = spark.table(f"{src}.customers").orderBy("customer_id").collect()
restaurants = spark.table(f"{src}.restaurants").orderBy("restaurant_id").collect()
menu = spark.table(f"{src}.menu_items").orderBy("item_id").collect()
weather = spark.table("workspace.food_bronze.weather_raw").orderBy("city").collect()

orders, order_items = [], []
for w in weather:
    daily = json.loads(w.raw_json)["daily"]
    city_customers = [c for c in customers if c.city == w.city]
    city_restaurants = [r for r in restaurants if r.city == w.city]

    for day, rain in zip(daily["time"], daily["precipitation_sum"]):
        rainy = (rain or 0) > 5
        for _ in range(random.randint(10, 14) if rainy else random.randint(6, 10)):
            order_id = len(orders) + 1
            restaurant = random.choice(city_restaurants)
            created = datetime.fromisoformat(day) + timedelta(minutes=random.randint(600, 1380))
            cancelled = random.random() < (0.20 if rainy else 0.08)
            orders.append((
                order_id, random.choice(city_customers).customer_id,
                restaurant.restaurant_id,
                "cancelled" if cancelled else "delivered",
                created, created + timedelta(minutes=random.randint(10, 60)),
            ))
            items = [m for m in menu if m.restaurant_id == restaurant.restaurant_id]
            for m in random.sample(items, random.randint(1, 3)):
                order_items.append((order_id, m.item_id, random.randint(1, 3), m.price))

for rows, name in [(orders, "orders"), (order_items, "order_items")]:
    target = f"{src}.{name}"
    df = spark.createDataFrame(rows, spark.table(target).schema)
    df.write.mode("overwrite").insertInto(target)
    print(name, spark.table(target).count())

# COMMAND ----------

# MAGIC %sql
# MAGIC -- should return no rows
# MAGIC SELECT order_id, item_id, COUNT(*) AS copies
# MAGIC FROM workspace.food_source.order_items
# MAGIC GROUP BY order_id, item_id
# MAGIC HAVING COUNT(*) > 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT status,
# MAGIC        COUNT(*) AS orders,
# MAGIC        ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS pct
# MAGIC FROM workspace.food_source.orders
# MAGIC GROUP BY status;