# RainCheck: Food Delivery Data Pipeline

This project explores how food delivery sales and cancellations behave, including the effect of rain. Order data is simulated and combined with weather data from Open-Meteo, processed through Bronze, Silver and Gold layers, and shown in a Databricks dashboard.

**Status:** Version 1 complete. Streaming and scheduling are planned.

## Architecture
![Architecture diagram](docs/Raincheck%20Food%20Delivery%20Data%20Pipeline.drawio.png)

## Dashboard
![RainCheck dashboard](dashboard/raincheck.png)

## Findings (simulated data)
| Day type | Avg orders per city per day | Cancellation % |
|---|---|---|
| Dry | 8 | 7.6 |
| Rainy (over 5 mm) | 12 | 20.3 |

The rain effect was deliberately built into the generated orders. These results
show the pipeline carries it through correctly, not real-world behaviour.

## Roadmap
- Streaming order events with Auto Loader
- Scheduling with Lakeflow Jobs
- More data quality checks
- Review sentiment
