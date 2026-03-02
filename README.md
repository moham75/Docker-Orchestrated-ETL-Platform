
# 🐳 Docker Data Engineering Pipeline

## Overview
Containerised batch ETL pipeline built with Docker Compose.
Processes Excel transaction data, loads it into PostgreSQL, and schedules daily runs using Airflow.

## Tech Stack
- Docker & Docker Compose
- Python 3.11 (Pandas)
- PostgreSQL 15
- Apache Airflow 2.8.1
- Redis 7
- pgAdmin 4

## Architecture
Excel Files → Python ETL → PostgreSQL → Aggregations → Airflow Scheduler

## Data Model
- fact_transactions
- dim_merchants
- dim_customers
- daily_merchant_metrics (includes rolling 3‑day GMV)

## Features
- Data cleaning & transformation
- Idempotent ETL design
- Daily scheduled DAG (2 AM)
- Docker networking between services
- Persistent database volume

## Run
docker compose up --build

Airflow UI: http://localhost:8080  
pgAdmin UI: http://localhost:8081  

---
Author: Moham  
Data Engineering | Docker | SQL | Python | Airflow
