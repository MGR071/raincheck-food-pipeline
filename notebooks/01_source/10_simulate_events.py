# Databricks notebook source
import json, random, time, uuid
from datetime import datetime

spark.sql("CREATE VOLUME IF NOT EXISTS workspace.food_bronze.landing")
path = "/Volumes/workspace/food_bronze/landing/order_events"
dbutils.fs.mkdirs(path)

events = [
    {"event_id": str(uuid.uuid4()),
     "order_id": random.randint(1, 5373),
     "status": random.choice(["accepted", "cooking", "picked_up", "delivered"]),
     "event_time": datetime.now().isoformat()}
    for _ in range(20)
]

with open(f"{path}/events_{int(time.time())}.json", "w") as f:
    f.write("\n".join(json.dumps(e) for e in events))
print("wrote", len(events), "events")