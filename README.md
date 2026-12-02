# Docker Task — Containerize a Web App

## Project Overview

This project demonstrates containerization of a Python Flask web application using Redis as its backend data store.

The application tracks website visits using Redis. Docker CLI, Dockerfile, Docker Networking, Docker Volumes, Docker Hub, Docker Compose, and monitoring tools are used to build, run, manage, and monitor the application.

The project also includes container security scanning and real-time application and container monitoring.

## Technologies Used

- Python
- Flask
- Redis
- Docker
- Docker Compose
- Docker Hub
- Trivy
- Prometheus
- Grafana
- cAdvisor

## Project Structure

```text
docker-task/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── README.md
│
├── prometheus/
│   └── prometheus.yml
│
└── screenshots/
```

## Part 1 — Docker Basics

Practiced basic Docker commands:

```powershell
docker run -d --name web -p 8082:80 nginx
docker ps
docker ps -a
docker logs web
docker exec -it web bash
docker stop web
docker rm web
docker images
docker rmi nginx
```

Nginx was successfully started and accessed through `http://localhost:8082`.

### Screenshots

![Nginx Welcome Page](screenshots/Local%20Host.PNG)

![Running Containers](screenshots/Running%20Containers.PNG)

![Docker Commands](screenshots/Docker%20Commands.PNG)

![Container Logs](screenshots/container-logs.PNG)

![Container Exec](screenshots/container-exec.PNG)

![Docker Image Removal](screenshots/docker-rmi.PNG)

## Part 2 — Dockerfile

Created a Dockerfile using `python:3.12-slim` as the base image.

Built the image:

```powershell
docker build -t visit-counter:v1 .
docker images visit-counter
```

The Flask application image was built successfully.

![Docker Image Build](screenshots/docker-image-build.PNG)

![Image Size and Network](screenshots/image-size-and-network.PNG)

## Part 3 — Docker Networking

Created a custom Docker network and connected the Flask and Redis containers.

```powershell
docker network create app-net

docker run -d --name redis --network app-net redis:7-alpine

docker run -d --name web-app --network app-net -p 5002:5000 -e REDIS_HOST=redis visit-counter:v1
```

The Flask application communicates with Redis using the hostname `redis` through Docker's internal DNS.

Tested the application at:

`http://localhost:5002`

![Flask Container](screenshots/11-flask-container.PNG)

![Redis Visit Counter](screenshots/12-redis-visit-counter.PNG)

## Part 4 — Docker Volumes

Tested Redis data persistence.

First, Redis was run without a volume. After removing and recreating the container, the visit counter reset.

Then a named volume was used:

```powershell
docker run -d --name redis --network app-net -v redis-data:/data redis:7-alpine redis-server --appendonly yes
```

After removing and recreating the Redis container with the same volume, the visit counter data was preserved.

![Redis Data Reset](screenshots/13-redis-data-reset.PNG)

![Redis Volume Persistence](screenshots/15-redis-volume-persistence.PNG)

## Part 5 — Docker Hub

Logged in to Docker Hub, tagged the images, and pushed them to the repository.

### Published Images

**Original Image (v1):**

```powershell
docker tag visit-counter:v1 shereenhasnain/visit-counter:v1
docker push shereenhasnain/visit-counter:v1
docker pull shereenhasnain/visit-counter:v1
```

**Security-Updated Image (v3):**

```powershell
docker tag visit-counter:v3 shereenhasnain/visit-counter:v3
docker push shereenhasnain/visit-counter:v3
docker pull shereenhasnain/visit-counter:v3
```

**Docker Hub Repository:**

https://hub.docker.com/r/shereenhasnain/visit-counter

Both images were successfully published to Docker Hub.

![Docker Hub Setup](screenshots/Docker%20Hub%20Setup.PNG)

![Docker Hub Push](screenshots/Docker%20Hub%20Push.PNG)

![Docker Hub Pull](screenshots/docker-hub-pull.PNG)

![Docker Hub Run](screenshots/docker-hub-run.PNG)

## Part 6 — Docker Compose

Configured Flask and Redis services in `docker-compose.yml`.

Started the application:

```powershell
docker compose up -d --build
```

Verified running containers:

```powershell
docker compose ps
```

Checked application logs:

```powershell
docker compose logs
```

Tested the application at `http://localhost:5002`.

Stopped and removed containers:

```powershell
docker compose down
```

Removed containers and the Compose volume:

```powershell
docker compose down -v
```

`docker compose down` preserves named volumes, while `docker compose down -v` also removes the Compose-managed named volumes.

![Docker Compose](screenshots/Docker%20Compose.PNG)

![Docker Compose Logs](screenshots/docker-compose-logs.PNG)

## Part 7 — Monitoring with Prometheus, Grafana & cAdvisor

Implemented container and application monitoring using Prometheus, Grafana, and cAdvisor.

### 1. Prometheus

Configured Prometheus to collect metrics from the Flask application and cAdvisor.

The configuration is stored in:

`prometheus/prometheus.yml`

Prometheus scrapes metrics from:

- Flask application: `web:5000/metrics`
- cAdvisor: `cadvisor:8080`

Configured a 5-second scrape interval.

Prometheus dashboard:

`http://localhost:9090`

Verified that both Flask and cAdvisor targets were UP on the Prometheus Targets page.

![Prometheus Targets](screenshots/Prometheus%20Targets.PNG)

### 2. Flask Application Metrics

Integrated `prometheus-flask-exporter` into the Flask application.

Updated `requirements.txt`:

```text
flask
redis
prometheus-flask-exporter
```

The Flask application exposes Prometheus metrics through:

`http://localhost:5002/metrics`

These metrics help monitor application-level activity, including HTTP requests and process information.

### 3. cAdvisor

Added cAdvisor to monitor Docker containers.

cAdvisor provides container-level resource usage metrics, including:

- CPU usage
- Memory usage
- Container statistics

cAdvisor dashboard:

`http://localhost:8083`

![cAdvisor Screenshot 1](screenshots/CAdvisor%201.PNG)

![cAdvisor Screenshot 2](screenshots/CAdvisor%202.PNG)

![cAdvisor Screenshot 3](screenshots/CAdvisor%203.PNG)

![cAdvisor Screenshot 4](screenshots/CAdvisor%204.PNG)

### 4. Grafana

Connected Grafana to Prometheus as its metrics data source.

Grafana dashboard:

`http://localhost:3000`

Created monitoring panels to visualize:

- Flask HTTP request count
- Flask application health
- Flask process memory usage
- Docker container CPU usage
- Docker container memory usage

Used PromQL queries to retrieve and visualize metrics.

**Docker CPU Usage:**

```promql
rate(container_cpu_usage_seconds_total[1m]) * 100
```

**Docker Memory Usage:**

```promql
container_memory_working_set_bytes / 1024 / 1024
```

**Flask Application Health:**

```promql
up{job="flask-app"}
```

**Flask Process Memory:**

```promql
process_resident_memory_bytes / 1024 / 1024
```

![Grafana Dashboard](screenshots/Grafana%20Dashboard.PNG)

## Questions and Answers

### 1. Why do we copy requirements.txt before app.py in the Dockerfile?

Docker caches each build layer. Dependencies usually do not change frequently, so copying `requirements.txt` and installing dependencies before copying `app.py` allows Docker to reuse the cached dependency layer when only application code changes. This makes builds faster.

### 2. How does the Flask application connect to Redis using the name `redis`?

Both services are connected to the same Docker network. Docker provides internal DNS resolution, so the Flask application can use the Redis service/container name `redis` as its hostname instead of an IP address.

### 3. What is the difference between docker compose down and docker compose down -v?

- `docker compose down` removes the containers and network but preserves named volumes.
- `docker compose down -v` also removes the named volumes declared in the Compose configuration.

### 4. What is Prometheus?

Prometheus is an open-source monitoring and alerting toolkit that collects and stores metrics as time-series data.

### 5. What is Grafana?

Grafana is a visualization and monitoring platform used to create dashboards from metrics collected by data sources such as Prometheus.

### 6. What is cAdvisor?

cAdvisor collects and provides resource usage and performance information about running containers, including CPU and memory metrics.

### 7. What is PromQL?

PromQL is Prometheus Query Language. It is used to query, filter, and calculate metrics stored in Prometheus.

## Bonus Features & Security

The project includes additional Docker security and reliability improvements:

- **Non-root user:** The Flask application runs as a dedicated non-root user named `app`.
- **.dockerignore:** Excludes unnecessary files such as virtual environments, cache files, Git data, and environment files from the Docker build context.
- **HEALTHCHECK:** Docker checks whether the Flask application is responding on port 5000.
- **Restart Policy:** Docker Compose uses `unless-stopped` for both web and Redis services.
- **Trivy Security Scan:** Scanned the Docker image for HIGH and CRITICAL vulnerabilities.

### Trivy Scan Results

- Initial scan (`visit-counter:v2`): 54 HIGH findings and 0 CRITICAL findings.
- Updated image (`visit-counter:v3`): 53 findings remained after updating Debian packages.
- Final scan with `--ignore-unfixed`: 0 fixable HIGH/CRITICAL findings.
- Python package scan: 0 vulnerabilities detected.

The remaining OS findings were reported as unfixed by the Trivy vulnerability database at the time of scanning.

![Trivy Security Scan](screenshots/trivy-scan.PNG)

## Conclusion

Successfully containerized a Flask web application with Redis, tested Docker networking and persistent storage, published Docker images to Docker Hub, and managed multiple services using Docker Compose.

The project also demonstrates container security scanning and monitoring through Prometheus, Grafana, and cAdvisor.

This project provided hands-on experience with Docker fundamentals, container orchestration using Compose, persistent storage, security scanning, application metrics, and container resource monitoring.