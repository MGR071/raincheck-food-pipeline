# Databricks notebook source
import random
from datetime import datetime, timedelta
from decimal import Decimal

random.seed(42)  # same "random" data on every run
cities = ["Chennai", "Bengaluru", "Mumbai", "Delhi", "Hyderabad", "Kolkata"]
dishes = ["Biryani", "Dosa", "Pizza", "Burger", "Noodles", "Paneer Roll"]

customers = [
    (i, f"Customer {i}", random.choice(cities),
     datetime(2026, 1, 1) + timedelta(days=random.randint(0, 180)))
    for i in range(1, 501)
]

# 5 restaurants in each city
restaurants = [(i, f"Restaurant {i}", cities[(i - 1) % 6]) for i in range(1, 31)]

# 4 dishes per restaurant
menu_items = []
for r_id, _, _ in restaurants:
    for dish in random.sample(dishes, 4):
        price = Decimal(random.randrange(80, 401, 10))
        menu_items.append((len(menu_items) + 1, r_id, dish, price))

def load(rows, table):
    target = f"workspace.food_source.{table}"
    schema = spark.table(target).schema
    spark.createDataFrame(rows, schema).write.mode("overwrite").insertInto(target)
    print(table, spark.table(target).count())

load(customers, "customers")
load(restaurants, "restaurants")
load(menu_items, "menu_items")