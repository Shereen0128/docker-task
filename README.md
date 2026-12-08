# VisitOps — End-to-End DevOps Project

An end-to-end DevOps project demonstrating Docker containerization, application deployment, CI/CD automation, security scanning, and monitoring using modern DevOps tools.

## Project Overview

VisitOps is a Python Flask web application that tracks website visits using Redis as its backend data store.

The project started with Docker fundamentals and was extended into a complete DevOps workflow covering:

- Docker CLI and container management
- Dockerfile and image optimization
- Docker networking and volumes
- Docker Hub image publishing
- Docker Compose
- Jenkins CI/CD automation
- SonarQube code quality analysis
- Trivy container security scanning
- Prometheus application monitoring
- Grafana dashboards
- cAdvisor container monitoring

## Technologies Used

| Category | Tools |
|---|---|
| Application | Python, Flask |
| Backend Store | Redis |
| Containerization | Docker, Docker Compose |
| Image Registry | Docker Hub |
| CI/CD | Jenkins |
| Code Quality | SonarQube |
| Security Scanning | Trivy |
| Monitoring | Prometheus, Grafana, cAdvisor |
| Testing | Pytest |
| Version Control | Git, GitHub |

## Project Structure

```text
docker-task/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Dockerfile.test
├── docker-compose.yml
├── Jenkinsfile
├── sonar-project.properties
├── .dockerignore
├── README.md
│
├── tests/
│   └── test_app.py
│
├── jenkins/
│   └── Dockerfile
│
├── prometheus/
│   └── prometheus.yml
│
└── screenshots/
```

## Part 1 — Docker Basics

Practiced essential Docker commands for running, inspecting, managing, and removing containers and images.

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

Successfully launched the Nginx container and accessed its welcome page.

URL: `http://localhost:8082`

### Screenshots

![Nginx Welcome Page](screenshots/Local%20Host.PNG)

![Running Containers](screenshots/Running%20Containers.PNG)

![Docker Commands](screenshots/Docker%20Commands.PNG)

![Container Logs](screenshots/container-logs.PNG)

![Container Exec](screenshots/container-exec.PNG)

![Docker Image Removal](screenshots/docker-rmi.PNG)

## Part 2 — Dockerfile and Image Building

Created a Dockerfile using `python:3.12-slim` as the base image to containerize the Flask application.

Built the application image:

```powershell
docker build -t visit-counter:v1 .
docker images visit-counter
```

The Flask application image was built successfully.

### Screenshots

![Docker Image Build](screenshots/docker-image-build.PNG)

![Image Size and Network](screenshots/image-size-and-network.PNG)

## Part 3 — Docker Networking

Created a custom Docker network to enable communication between the Flask application and Redis.

```powershell
docker network create app-net

docker run -d --name redis --network app-net redis:7-alpine

docker run -d --name web-app --network app-net -p 5002:5000 -e REDIS_HOST=redis visit-counter:v1
```

Both containers communicate through Docker's internal DNS resolution.

The Flask application uses the hostname `redis` to connect to the Redis container instead of relying on a hardcoded IP address.

Application URL:

`http://localhost:5002`

### Screenshots

![Flask Container](screenshots/11-flask-container.PNG)

![Redis Visit Counter](screenshots/12-redis-visit-counter.PNG)

## Part 4 — Docker Volumes and Data Persistence

Tested Redis data persistence using Docker volumes.

Initially, Redis was run without persistent storage. After removing and recreating the container, the visit counter reset.

Then a named volume was configured:

```powershell
docker run -d --name redis --network app-net -v redis-data:/data redis:7-alpine redis-server --appendonly yes
```

After recreating the Redis container with the same volume, the visit counter data was preserved.

This demonstrated how Docker volumes maintain application data independently of container lifecycle.

### Screenshots

![Redis Data Reset](screenshots/13-redis-data-reset.PNG)

![Redis Volume Persistence](screenshots/15-redis-volume-persistence.PNG)

## Part 5 — Docker Hub

Published Docker images to Docker Hub to make the application image available for pulling and running in other environments.

### Original Image (v1)

```powershell
docker tag visit-counter:v1 shereenhasnain/visit-counter:v1
docker push shereenhasnain/visit-counter:v1
docker pull shereenhasnain/visit-counter:v1
```

### Security-Updated Image (v3)

```powershell
docker tag visit-counter:v3 shereenhasnain/visit-counter:v3
docker push shereenhasnain/visit-counter:v3
docker pull shereenhasnain/visit-counter:v3
```

Docker Hub Repository:

https://hub.docker.com/r/shereenhasnain/visit-counter

Both image versions were successfully published.

### Screenshots

![Docker Hub Setup](screenshots/Docker%20Hub%20Setup.PNG)

![Docker Hub Push](screenshots/Docker%20Hub%20Push.PNG)

![Docker Hub Pull](screenshots/docker-hub-pull.PNG)

![Docker Hub Run](screenshots/docker-hub-run.PNG)

## Part 6 — Docker Compose

Configured Flask and Redis services using Docker Compose to simplify multi-container application management.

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

Stopped and removed containers:

```powershell
docker compose down
```

Removed containers and Compose-managed named volumes:

```powershell
docker compose down -v
```

**Important:** `docker compose down` preserves named volumes, while `docker compose down -v` also removes Compose-managed named volumes.

### Screenshots

![Docker Compose](screenshots/Docker%20Compose.PNG)

![Docker Compose Logs](screenshots/docker-compose-logs.PNG)

## Part 7 — Monitoring with Prometheus, Grafana and cAdvisor

Implemented application and container monitoring using Prometheus, Grafana, and cAdvisor.

### 1. Prometheus

Configured Prometheus to collect metrics from the Flask application and cAdvisor.

Configuration file:

`prometheus/prometheus.yml`

Prometheus scrape targets:

- Flask application: `web:5000/metrics`
- cAdvisor: `cadvisor:8080`

Configured a 5-second scrape interval.

Prometheus URL:

`http://localhost:9090`

Verified that Flask and cAdvisor targets were UP on the Prometheus Targets page.

![Prometheus Targets](screenshots/Prometheus%20Targets.PNG)

### 2. Flask Application Metrics

Integrated `prometheus-flask-exporter` into the Flask application.

Updated `requirements.txt`:

```text
flask
redis
prometheus-flask-exporter
```

The application exposes Prometheus metrics through:

`http://localhost:5002/metrics`

These metrics provide application-level information, including HTTP request activity and process statistics.

### 3. cAdvisor

Added cAdvisor to monitor Docker containers and their resource consumption.

Metrics include:

- CPU usage
- Memory usage
- Container statistics

cAdvisor URL:

`http://localhost:8083`

![cAdvisor Screenshot 1](screenshots/CAdvisor%201.PNG)

![cAdvisor Screenshot 2](screenshots/CAdvisor%202.PNG)

![cAdvisor Screenshot 3](screenshots/CAdvisor%203.PNG)

![cAdvisor Screenshot 4](screenshots/CAdvisor%204.PNG)

### 4. Grafana

Connected Grafana to Prometheus as its metrics data source.

Grafana URL:

`http://localhost:3000`

Created monitoring panels to visualize:

- Flask HTTP request count
- Flask application health
- Flask process memory usage
- Docker container CPU usage
- Docker container memory usage

Used PromQL queries to retrieve and visualize monitoring metrics.

**Docker CPU Usage**

```promql
rate(container_cpu_usage_seconds_total[1m]) * 100
```

**Docker Memory Usage**

```promql
container_memory_working_set_bytes / 1024 / 1024
```

**Flask Application Health**

```promql
up{job="flask-app"}
```

**Flask Process Memory**

```promql
process_resident_memory_bytes / 1024 / 1024
```

![Grafana Dashboard](screenshots/Grafana%20Dashboard.PNG)

## Part 8 — Jenkins CI/CD Pipeline

Extended VisitOps with an automated CI/CD pipeline using Jenkins.

The pipeline automates Docker image building, application testing, code quality analysis, security scanning, and deployment.

### Pipeline Workflow

```text
GitHub Repository
       |
       v
   Jenkins
       |
       v
  Docker Build
       |
       v
 Automated Tests
       |
       v
 SonarQube Analysis
       |
       v
  Trivy Security Scan
       |
       v
    Deployment
       |
       v
 Flask + Redis
```

### Pipeline Stages

**1. Build**

Builds the Flask application Docker image.

**2. Test**

Runs automated Python tests using pytest.

**3. SonarQube Analysis**

Performs static code analysis to identify code quality issues.

**4. Security Scan**

Uses Trivy to scan the Docker image for known vulnerabilities.

**5. Deploy**

Deploys the Redis and Flask services using Docker Compose.

Deployment command:

```bash
docker compose up -d redis web
```

The deployment uses a separate host port (`5003`) to avoid conflicts with the existing application running on port `5002`.

### Jenkins Pipeline Verification

The pipeline completed successfully with:

- Docker image build successful.
- Automated tests passed (2/2).
- SonarQube analysis successful.
- Trivy vulnerability scan completed.
- Redis and Flask deployment successful.
- Application verified through the browser.

### SonarQube

SonarQube was integrated with Jenkins to perform automated static code analysis.

Project key: `visitops`

Project name: `VisitOps`

### Trivy

Trivy was integrated into the Jenkins pipeline to scan the Docker image for known security vulnerabilities.

The scan completed and reported vulnerabilities for review. A successful scan execution does not mean the image is vulnerability-free.

## Part 9 — Security and Reliability Improvements

Additional improvements implemented in the project:

- **Non-root application user:** Runs the Flask application using a dedicated non-root user.
- **.dockerignore:** Excludes unnecessary files from the Docker build context.
- **Docker HEALTHCHECK:** Checks application availability.
- **Restart policies:** Configured restart behavior for application services.
- **Trivy scanning:** Checks Docker images for known vulnerabilities.
- **Automated testing:** Validates application behavior before deployment.

### Trivy Security Scan

Trivy was used to scan multiple application image versions.

Previously recorded scan results included:

- Initial image (`visit-counter:v2`): 54 HIGH findings and 0 CRITICAL findings.
- Updated image (`visit-counter:v3`): 53 findings remained after updating Debian packages.
- A scan using `--ignore-unfixed` reported no fixable HIGH/CRITICAL findings.
- An earlier Python package scan reported no vulnerabilities.

The latest Jenkins pipeline scan also reported vulnerabilities. These findings should be reviewed and remediated where fixes are available.

![Trivy Security Scan](screenshots/trivy-scan.PNG)

## Application and Monitoring URLs

| Service | Local URL |
|---|---|
| VisitOps Application (Compose) | http://localhost:5002 |
| VisitOps Application (Jenkins deployment) | http://localhost:5003 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| cAdvisor | http://localhost:8083 |
| Jenkins | http://localhost:8082 |
| SonarQube | http://localhost:9000 |

These URLs are for the local development environment and assume the corresponding services are running.

## Run the Application Locally

### Prerequisites

- Docker Desktop
- Git

### Clone the Repository

```bash
git clone https://github.com/Shereen0128/docker-task.git
cd docker-task
```

### Start the Services

```bash
docker compose up -d --build
```

### Verify Running Containers

```bash
docker compose ps
```

### View Logs

```bash
docker compose logs
```

Open the application:

`http://localhost:5002`

## Automated Testing

The project includes automated tests using pytest.

Tests verify:

- Flask application HTTP response.
- Redis visit counter functionality.
- Correct interaction with the Redis counter.

The Jenkins pipeline executes the automated tests as part of the CI/CD workflow.

Latest pipeline result: **2 tests passed.**

## Questions and Answers

### 1. Why do we copy requirements.txt before app.py in the Dockerfile?

Docker caches build layers. Dependencies usually do not change as frequently as application code. Copying `requirements.txt` and installing dependencies first allows Docker to reuse the dependency layer when only application code changes, making subsequent builds faster.

### 2. How does Flask connect to Redis using the hostname `redis`?

Both services are connected to the same Docker network. Docker provides internal DNS resolution, allowing Flask to use the Redis service name as its hostname instead of a hardcoded IP address.

### 3. What is the difference between `docker compose down` and `docker compose down -v`?

- `docker compose down` removes containers and networks while preserving named volumes.
- `docker compose down -v` also removes the Compose-managed named volumes.

### 4. What is Prometheus?

Prometheus is an open-source monitoring and alerting toolkit that collects and stores metrics as time-series data.

### 5. What is Grafana?

Grafana is a visualization and monitoring platform used to create dashboards from metrics collected by data sources such as Prometheus.

### 6. What is cAdvisor?

cAdvisor collects resource usage and performance information about running containers, including CPU and memory metrics.

### 7. What is PromQL?

PromQL is Prometheus Query Language. It is used to query, filter, and calculate metrics stored in Prometheus.

### 8. What is Jenkins?

Jenkins is an automation server used to build CI/CD pipelines and automate software development workflows.

### 9. What is SonarQube?

SonarQube is a code quality and static analysis platform that helps identify bugs, vulnerabilities, and code quality issues.

### 10. What is Trivy?

Trivy is an open-source security scanner used to identify vulnerabilities in container images, filesystems, and other software artifacts.

### 11. What is CI/CD?

Continuous Integration (CI) automates the process of integrating and testing code changes. Continuous Delivery or Deployment (CD) automates the process of preparing or deploying application releases.

## Learning Outcomes

Through this project, I gained hands-on experience with:

- Building and managing Docker images and containers.
- Creating custom Docker networks.
- Managing persistent storage using Docker volumes.
- Publishing images to Docker Hub.
- Managing multi-container applications using Docker Compose.
- Creating Jenkins CI/CD pipelines.
- Running automated tests using pytest.
- Performing static code analysis using SonarQube.
- Scanning container images using Trivy.
- Monitoring application metrics using Prometheus.
- Building Grafana monitoring dashboards.
- Monitoring container resources using cAdvisor.
- Troubleshooting Docker networking, ports, and deployment issues.

## Conclusion

VisitOps demonstrates an end-to-end practical DevOps workflow, starting from Docker fundamentals and progressing to automated CI/CD, security scanning, and monitoring.

The project combines a Flask application and Redis with Docker Compose, Jenkins, SonarQube, Trivy, Prometheus, Grafana, and cAdvisor.

It provided practical experience in containerization, automation, application deployment, monitoring, and troubleshooting.

## Author

**Shereen Hasnain**

GitHub: https://github.com/Shereen0128

Project Repository: https://github.com/Shereen0128/docker-task

Docker Hub: https://hub.docker.com/r/shereenhasnain/visit-counter