# RainCheck: Food Delivery Data Pipeline

This project explores how food delivery sales and cancellations behave, including the effect of rain. Order data is simulated and combined with weather data from Open-Meteo, processed through Bronze, Silver and Gold layers, and shown in a Databricks dashboard.

**Status:** Core pipeline, Auto Loader ingestion, job orchestration and data quality checks complete.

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
- A Lakeflow job runs ten tasks in dependency order (started manually).
- A quality gate stops the sales Gold table from building if the data checks fail.
- Auto Loader ingests simulated order status events in triggered batches,
  processed through Bronze, Silver and Gold.

![Job graph](dashboard/job_graph.png)

## Roadmap
- Scheduled runs
- Quality checks for order events
- Review sentiment
