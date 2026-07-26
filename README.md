# Learn AWS Monitoring with Prometheus and Grafana

This project is a simple monitoring demo built to learn how application metrics can be collected, visualized, and monitored using Prometheus and Grafana.

It includes:
- a Flask application that exposes custom metrics
- Prometheus for scraping metrics
- Grafana for visualizing metrics in a dashboard
- Docker Compose to run the full stack together

## Project Overview

The goal of this project is to demonstrate a basic observability setup where:
1. An application generates metrics.
2. Prometheus collects those metrics.
3. Grafana displays them through a user-friendly dashboard.

This is useful for understanding the basics of monitoring, alerting, and metric-based troubleshooting.

## Services

The Docker Compose setup starts these services:

- Application: a Flask-based demo app running on port 5000
- Prometheus: metrics collection server running on port 9090
- Grafana: dashboard visualization tool running on port 3000

## Folder Structure

- application/ - Flask app source code and Docker setup
- docker-compose.yml - defines all services
- prometheus.yml - Prometheus scrape configuration
- README.md - project documentation

## Prerequisites

Before running the project, make sure you have:
- Docker installed
- Docker Compose installed
- Basic knowledge of containerized applications

## How to Run

From the project directory, run:

```bash
docker compose up --build
```

This will build and start all services.

## Access URLs

Once the containers are running, open the following in your browser:

- Application: http://localhost:5000/
- Prometheus: http://localhost:9090/
- Grafana: http://localhost:3000/

## Application Endpoints

The Flask app exposes these useful endpoints:

- / - home page
- /api/products - sample products API
- /api/orders - sample orders API
- /error - simulates an error response
- /metrics - exposes Prometheus metrics
- /health - health check endpoint

## Metrics Being Collected

The sample Flask app generates metrics such as:
- request counts
- active users
- request duration
- error rate information

These metrics are exposed in Prometheus format at /metrics.

## Prometheus Configuration

Prometheus is configured to scrape metrics from the Flask application every 5 seconds.

The scrape configuration is defined in:
- prometheus.yml

## Grafana Setup

After starting Grafana:
1. Open http://localhost:3000
2. Log in with:
   - Username: admin
   - Password: admin
3. Add Prometheus as a data source
4. Create dashboards to visualize metrics

## Stop the Project

To stop and remove the containers:

```bash
docker compose down
```

To remove volumes as well:

```bash
docker compose down -v
```

## Learning Notes

This project helps you understand:
- how monitoring systems work
- how Prometheus scrapes application metrics
- how Grafana visualizes monitoring data
- how to containerize a monitoring stack using Docker Compose

## Useful Next Steps

You can extend this project by:
- adding alerts in Prometheus
- creating richer Grafana dashboards
- integrating AWS monitoring services later
- exposing more application metrics

This is a beginner-friendly starting point for learning monitoring and observability concepts.
