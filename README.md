# 🐳 Container OS Inspector

A lightweight container monitoring web application built with **FastAPI, Docker, Docker Compose, and Nginx**.

Container OS Inspector provides a web-based dashboard to inspect system information, resource utilization, running processes, container status, application events, and Nginx access logs.

The application runs inside a Docker container behind an Nginx reverse proxy.

## ✨ Features

- **System Information:** Hostname, operating system, kernel version, and uptime.
- **Resource Monitoring:** CPU and memory utilization.
- **Process Monitoring:** Displays up to 20 running processes with PID, name, and status.
- **Container Information:** Container hostname and Docker environment detection.
- **Command Execution:** Executes a simulated `sleep 10` command and records the operation.
- **Event Logging:** Stores application events using a persistent Docker volume.
- **Nginx Log Monitoring:** Displays the latest 20 Nginx access log entries.
- **Health Monitoring:** Docker healthcheck verifies application availability.
- **Web Dashboard:** Interactive monitoring interface built with HTML and CSS.

## 🏗️ Architecture

The project consists of two Docker services:

1. **inspector_app:** FastAPI application responsible for system monitoring and API endpoints.
2. **nginx_web:** Nginx reverse proxy that receives external HTTP requests and forwards them to the FastAPI application.

```text
              Web Browser
                   |
                   | HTTP :8080
                   v
             +-----------+
             |   Nginx   |
             | nginx_web |
             +-----------+
                   |
                   | Docker Network
                   | Port 8000
                   v
          +-------------------+
          |    FastAPI App    |
          |   inspector_app   |
          +-------------------+
                   |
          +--------+--------+
          |                 |
          v                 v
    System Monitoring   Event Logging
       (psutil)         (/data volume)

          Nginx Access Logs
                  |
                  v
          Shared Docker Volume
```

### Docker Infrastructure

- **Network:** Isolated bridge network (`inspector_network`).
- **Persistent Storage:** `events_data` and `nginx_logs` Docker volumes.
- **Healthcheck:** Checks the FastAPI `/health` endpoint.
- **Restart Policy:** `unless-stopped` for both services.
- **Reverse Proxy:** Nginx forwards requests to `inspector_app:8000`.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| FastAPI | Backend and REST API |
| Uvicorn | ASGI server |
| psutil | System monitoring |
| HTML & CSS | Dashboard interface |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| Nginx | Reverse proxy |
| Docker Volumes | Persistent data storage |

## 📁 Project Structure

```text
container-os-inspector/
│
├── app/
│   ├── main.py
│   ├── monitor.py
│   ├── static/
│   │   └── style.css
│   └── templates/
│       └── index.html
│
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── requirements.txt
├── .dockerignore
└── .gitignore
```

## 🚀 Getting Started

### Prerequisites

Make sure you have installed:

- Docker
- Docker Compose (Docker Compose plugin)

### 1. Clone the Repository

```bash
git clone https://github.com/Muh-7/container-os-inspector.git
```

```bash
cd container-os-inspector
```

### 2. Build and Start the Containers

```bash
docker compose up -d --build
```

### 3. Check Container Status

```bash
docker compose ps
```

### 4. View Application Logs

```bash
docker compose logs -f
```

### 5. Stop the Application

```bash
docker compose down
```

To stop the application and remove its persistent volumes:

```bash
docker compose down -v
```

**Warning:** The `-v` option deletes the project's Docker volumes and their stored data.

## 🌐 Accessing the Application

Once the containers are running, open:

**Dashboard:**

http://localhost:8080

**Health Check:**

http://localhost:8080/health

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web monitoring dashboard |
| GET | `/health` | Application health status |
| GET | `/api/system` | System information |
| GET | `/api/resources` | CPU and memory usage |
| GET | `/api/processes` | Running processes |
| GET | `/api/container` | Container information |
| POST | `/api/actions/sleep` | Execute sleep command |
| GET | `/api/events` | Retrieve application events |
| GET | `/api/nginx-logs` | Retrieve Nginx access logs |

## 🧪 Testing the API

You can test the health endpoint using:

```bash
curl http://localhost:8080/health
```

Expected response:

```json
{
  "status": "healthy",
  "application": "inspector_app"
}
```

## 💾 Persistent Storage

The application uses two Docker named volumes:

- `events_data`: Stores application events in `/data/events.log`.
- `nginx_logs`: Stores Nginx access logs and shares them with the FastAPI application.

This ensures that application event data and access logs can persist independently of the container lifecycle.

## 🎯 Project Objectives

This project was developed as a practical assignment to demonstrate:

- Containerizing Python applications.
- Managing multi-container applications using Docker Compose.
- Configuring an Nginx reverse proxy.
- Implementing container-to-container communication.
- Working with Docker networks and persistent volumes.
- Monitoring system resources and application processes.
- Implementing application health checks.
- Collecting and displaying application and web server logs.

---

**Developed by [Muhammad Kassem Alsehoum](https://github.com/Muh-7)**

GitHub: [Muh-7](https://github.com/Muh-7)
