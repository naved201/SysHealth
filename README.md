# SysHealth

SysHealth is a system metrics monitoring service designed to demonstrate real-world observability and alerting. 
It collects system metrics from multiple machines, stores time-series data, visualises health in dashboards, and proactively raises alerts when abnormal behaviour is detected.
The project currently serves two hosts but has been designed to be scalable and monitor multiple hosts simultaneously. 

## Key Features

* Metrics Collection:
  - CPU usage in real time (%)
  - Memory usage in real time (%)
  - Disk usage in real time (%)

* Visualisation:
  - Grafana dashboards showing per-host and comparative metrics.
 
* Alerting:
  - Alerts can be delivered to an API and persisted to PostgreSQL.
 
## Setup Instructions

Clone the repo and from the infra directory run:
```
docker compose up -d --build
```

... To be continued...
