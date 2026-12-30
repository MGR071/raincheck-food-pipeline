# RainCheck: Food Delivery Data Pipeline

This project explores how food delivery sales and cancellations behave, including the effect of rain. Order data is simulated and combined with weather data from Open-Meteo, processed through Bronze, Silver and Gold layers, and shown in a Databricks dashboard.

**Status:** Version 2 complete.

## Architecture
![Architecture diagram](docs/Raincheck%20Food%20Delivery%20Data%20Pipeline.drawio.png)

## Dashboard
![Dashboard](dashboard/raincheck.png)

## Findings (simulated data)
| Day type | Avg orders per city per day | Cancellation % |
|---|---|---|
| Dry | 8 | 7.6 |
| Rainy (over 5 mm) | 12 | 20.3 |

The rain effect was deliberately built into the generated orders. These results
show the pipeline carries it through correctly, not real-world behaviour.

## Orchestration and streaming
- A Lakeflow job runs twelve tasks in dependency order.
- Quality gates protect the sales and order status Gold tables.
- Auto Loader ingests simulated order status events in triggered batches.
- A daily schedule was tested and is paused to save free quota.

![Job graph](dashboard/job_graph.png)

## Review sentiment
A built-in Databricks AI function labels 50 simulated reviews, summarised by restaurant.

