# Databricks notebook source
s = "workspace.food_silver"

# Each query counts BAD rows, so 0 means pass
checks = {
    "duplicate events": f"""SELECT COUNT(*) FROM (
        SELECT event_id FROM {s}.order_events
        GROUP BY event_id HAVING COUNT(*) > 1)""",
    "unknown status": f"""SELECT COUNT(*) FROM {s}.order_events
        WHERE status IS NULL OR status NOT IN
        ('accepted', 'cooking', 'picked_up', 'delivered')""",
    "missing time": f"""SELECT COUNT(*) FROM {s}.order_events
        WHERE event_time IS NULL""",
    "event without an order": f"""SELECT COUNT(*) FROM {s}.order_events e
        LEFT ANTI JOIN {s}.orders o ON e.order_id = o.order_id""",
}

failed = []
for name, query in checks.items():
    bad = spark.sql(query).first()[0]
    print(name, "->", bad)
    if bad > 0:
        failed.append(name)

if failed:
    raise Exception(f"Quality checks failed: {failed}")