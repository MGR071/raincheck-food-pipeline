# Databricks notebook source
s = "workspace.food_silver"

# Each query counts BAD rows, so 0 means pass
checks = {
    "duplicate orders": f"""SELECT COUNT(*) FROM (
        SELECT order_id FROM {s}.orders GROUP BY order_id HAVING COUNT(*) > 1)""",
    "unknown status": f"""SELECT COUNT(*) FROM {s}.orders
        WHERE status IS NULL OR status NOT IN ('delivered', 'cancelled')""",
    "items without an order": f"""SELECT COUNT(*) FROM {s}.order_items i
        LEFT ANTI JOIN {s}.orders o ON i.order_id = o.order_id""",
    "bad quantity or price": f"""SELECT COUNT(*) FROM {s}.order_items
        WHERE quantity IS NULL OR quantity <= 0
           OR unit_price IS NULL OR unit_price <= 0""",
}

failed = []
for name, query in checks.items():
    bad = spark.sql(query).first()[0]
    print(name, "->", bad)
    if bad > 0:
        failed.append(name)

if failed:
    raise Exception(f"Quality checks failed: {failed}")

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.food_silver.order_items VALUES (-1, 1, 1, 100);