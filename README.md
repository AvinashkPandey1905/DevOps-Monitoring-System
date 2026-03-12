# DevOps Monitoring System

A full-stack monitoring solution for applications and infrastructure using Prometheus, Grafana, Node Exporter, and Alertmanager.

## Overview

This project provides a ready-to-use monitoring stack containerized with Docker. It includes:
- **Prometheus**: For metrics collection and storage.
- **Grafana**: For visualization with pre-provisioned dashboards.
- **Alertmanager**: For managing alerts and notifications.
- **Node Exporter**: For host-level metrics (CPU, Memory, Disk).
- **Sample App**: A Python Flask application demonstrating custom metric instrumentation.
- **Entertainment Site Integration**: A Node.js server demonstrating real-world app monitoring.

## Tech Stack
- **Prometheus**
- **Grafana**
- **Docker & Docker Compose**
- **Python (Flask)**
- **Node.js (Express)**

## Getting Started

### Prerequisites
- Docker & Docker Compose installed.

### Installation
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd "Monitoring System DevOps"
   ```
2. Start the stack:
   ```bash
   docker-compose up -d --build
   ```

### Accessing the Tools
- **Grafana**: [http://localhost:3000](http://localhost:3000) (User: `admin`, Pass: `admin`)
- **Prometheus**: [http://localhost:9090](http://localhost:9090)
- **Alertmanager**: [http://localhost:9093](http://localhost:9093)

## Dashboards
The "System & App Monitor" dashboard is automatically provisioned and features:
- CPU & Memory usage.
- Application throughput (Total Requests).
- Application latency (Average response time).

## License
MIT
