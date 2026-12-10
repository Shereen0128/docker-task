# VisitOps --- End-to-End DevOps Project

An end-to-end DevOps project demonstrating Docker containerization,
multi-container deployment, CI/CD automation, security scanning,
monitoring, and cloud hosting with HTTPS.

## Live Application

**Production URL:** <https://visitops.duckdns.org/>

VisitOps is a Python Flask application that tracks website visits using
Redis as its backend data store. The application was first developed and
tested locally, then extended with a DevOps workflow and deployed to AWS
EC2.

## Project Overview

The project covers:

-   Docker CLI and container lifecycle management
-   Dockerfile creation and image building
-   Docker networking and persistent volumes
-   Docker Hub image publishing
-   Multi-container orchestration with Docker Compose
-   Automated testing with Pytest
-   Jenkins CI/CD pipeline
-   SonarQube code quality analysis
-   Trivy container image security scanning
-   Prometheus, Grafana, and cAdvisor monitoring
-   AWS EC2 deployment
-   Nginx reverse proxy
-   DuckDNS domain configuration and HTTPS access

## Technologies Used

  Category                     Tools
  ---------------------------- -------------------------------
  Application                  Python, Flask
  Backend Store                Redis
  Containerization             Docker, Docker Compose
  Image Registry               Docker Hub
  CI/CD                        Jenkins
  Automated Testing            Pytest
  Code Quality                 SonarQube
  Security Scanning            Trivy
  Monitoring                   Prometheus, Grafana, cAdvisor
  Web Server / Reverse Proxy   Nginx
  Cloud Platform               AWS EC2
  Operating System             Amazon Linux 2023
  DNS                          DuckDNS
  Version Control              Git, GitHub

## Architecture

### Local Development and CI/CD

``` text
                         GitHub Repository
                                |
                                v
                             Jenkins
                                |
              +-----------------+-----------------+
              |                 |                 |
              v                 v                 v
          Docker Build      Pytest Tests     SonarQube Analysis
                                                  |
                                                  v
                                           Trivy Image Scan
                                                  |
                                                  v
                                           Docker Deployment
                                                  |
                                                  v
                                         Flask Application
                                                  |
                                                  v
                                                Redis

Monitoring:
Prometheus  ---> Flask metrics and cAdvisor
Grafana     ---> Prometheus dashboards
cAdvisor    ---> Container resource metrics
```

### AWS Deployment

``` text
Browser
   |
   | HTTPS
   v
DuckDNS Domain
visitops.duckdns.org
   |
   v
AWS EC2 (Amazon Linux 2023)
   |
   v
Nginx Reverse Proxy
   |
   v
Flask Application Container
   |
   v
Redis Container
```

## Project Structure

``` text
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
    ├── Local Host.PNG
    ├── Running Containers.PNG
    ├── Docker Commands.PNG
    ├── container-logs.PNG
    ├── container-exec.PNG
    ├── docker-rmi.PNG
    ├── docker-image-build.PNG
    ├── image-size-and-network.PNG
    ├── 11-flask-container.PNG
    ├── 12-redis-visit-counter.PNG
    ├── 13-redis-data-reset.PNG
    ├── 15-redis-volume-persistence.PNG
    ├── Docker Hub Setup.PNG
    ├── Docker Hub Push.PNG
    ├── docker-hub-pull.PNG
    ├── docker-hub-run.PNG
    ├── Docker Compose.PNG
    ├── docker-compose-logs.PNG
    ├── Prometheus Targets.PNG
    ├── CAdvisor 1.PNG
    ├── Grafana Dashboard.PNG
    ├── trivy-scan.PNG
    └── visitops-live-https.png
```

## Part 1 --- Docker Fundamentals

Practiced essential Docker commands to run, inspect, manage, and remove
containers and images.

``` powershell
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

The Nginx welcome page was accessed locally at:

`http://localhost:8082`

### Screenshots

![Nginx Welcome Page](screenshots/Local%20Host.PNG)

![Running Containers](screenshots/Running%20Containers.PNG)

![Docker Commands](screenshots/Docker%20Commands.PNG)

![Container Logs](screenshots/container-logs.PNG)

![Container Exec](screenshots/container-exec.PNG)

![Docker Image Removal](screenshots/docker-rmi.PNG)

## Part 2 --- Dockerfile and Image Building

Created a Dockerfile using `python:3.12-slim` as the base image to
containerize the Flask application.

``` powershell
docker build -t visit-counter:v1 .
docker images visit-counter
```

The Flask application image was built successfully.

### Screenshots

![Docker Image Build](screenshots/docker-image-build.PNG)

![Image Size and Network](screenshots/image-size-and-network.PNG)

## Part 3 --- Docker Networking

Created a custom Docker network to enable communication between the
Flask application and Redis.

``` powershell
docker network create app-net

docker run -d --name redis --network app-net redis:7-alpine

docker run -d --name web-app --network app-net -p 5002:5000 -e REDIS_HOST=redis visit-counter:v1
```

Both containers communicate through Docker's internal DNS resolution.
The Flask application uses the hostname `redis` to connect to the Redis
container instead of relying on a hardcoded IP address.

Application URL:

`http://localhost:5002`

### Screenshots

![Flask Container](screenshots/11-flask-container.PNG)

![Redis Visit Counter](screenshots/12-redis-visit-counter.PNG)

## Part 4 --- Docker Volumes and Data Persistence

Tested Redis data persistence using Docker volumes.

Initially, Redis was run without persistent storage. After removing and
recreating the container, the visit counter reset. A named volume was
then configured:

``` powershell
docker run -d --name redis --network app-net -v redis-data:/data redis:7-alpine redis-server --appendonly yes
```

After recreating the Redis container with the same volume, the visit
counter data was preserved. This demonstrated how Docker volumes
maintain application data independently of container lifecycle.

### Screenshots

![Redis Data Reset](screenshots/13-redis-data-reset.PNG)

![Redis Volume Persistence](screenshots/15-redis-volume-persistence.PNG)

## Part 5 --- Docker Hub

Published Docker images to Docker Hub so the application image could be
pulled and run in other environments.

### Original Image (v1)

``` powershell
docker tag visit-counter:v1 shereenhasnain/visit-counter:v1
docker push shereenhasnain/visit-counter:v1
docker pull shereenhasnain/visit-counter:v1
```

### Updated Image (v3)

``` powershell
docker tag visit-counter:v3 shereenhasnain/visit-counter:v3
docker push shereenhasnain/visit-counter:v3
docker pull shereenhasnain/visit-counter:v3
```

**Docker Hub Repository:**
[shereenhasnain/visit-counter](https://hub.docker.com/r/shereenhasnain/visit-counter)

The `v3` image was pulled on the AWS EC2 server for the cloud
deployment.

### Screenshots

![Docker Hub Setup](screenshots/Docker%20Hub%20Setup.PNG)

![Docker Hub Push](screenshots/Docker%20Hub%20Push.PNG)

![Docker Hub Pull](screenshots/docker-hub-pull.PNG)

![Docker Hub Run](screenshots/docker-hub-run.PNG)

## Part 6 --- Docker Compose

Configured Flask and Redis services using Docker Compose to simplify
multi-container application management.

Start the application:

``` powershell
docker compose up -d --build
```

Verify running containers:

``` powershell
docker compose ps
```

Check application logs:

``` powershell
docker compose logs
```

Stop and remove containers:

``` powershell
docker compose down
```

Remove containers and Compose-managed named volumes:

``` powershell
docker compose down -v
```

**Note:** `docker compose down` preserves named volumes, while
`docker compose down -v` also removes Compose-managed named volumes.

### Screenshots

![Docker Compose](screenshots/Docker%20Compose.PNG)

![Docker Compose Logs](screenshots/docker-compose-logs.PNG)

## Part 7 --- Monitoring with Prometheus, Grafana, and cAdvisor

Implemented application and container monitoring using Prometheus,
Grafana, and cAdvisor.

### Prometheus

Configured Prometheus to collect metrics from the Flask application and
cAdvisor.

Configuration file: `prometheus/prometheus.yml`

Scrape targets:

-   Flask application: `web:5000/metrics`
-   cAdvisor: `cadvisor:8080`

Configured a 5-second scrape interval. Prometheus targets were checked
to verify that the configured endpoints were reachable.

Prometheus URL: `http://localhost:9090`

![Prometheus Targets](screenshots/Prometheus%20Targets.PNG)

### Flask Application Metrics

Integrated `prometheus-flask-exporter` into the Flask application. The
application exposes metrics at:

`http://localhost:5002/metrics`

These metrics provide application-level information, including HTTP
request activity and process statistics.

### cAdvisor

Added cAdvisor to monitor Docker containers and their resource
consumption, including CPU and memory usage.

cAdvisor URL: `http://localhost:8083`

![cAdvisor Screenshot 1](screenshots/CAdvisor%201.PNG)

![cAdvisor Screenshot 2](screenshots/CAdvisor%202.PNG)

![cAdvisor Screenshot 3](screenshots/CAdvisor%203.PNG)

![cAdvisor Screenshot 4](screenshots/CAdvisor%204.PNG)

### Grafana

Connected Grafana to Prometheus as its metrics data source and created
dashboard panels for:

-   Flask HTTP request count
-   Flask application health
-   Flask process memory usage
-   Docker container CPU usage
-   Docker container memory usage

Grafana URL: `http://localhost:3000`

Example PromQL queries:

**Docker CPU Usage**

``` promql
rate(container_cpu_usage_seconds_total[1m]) * 100
```

**Docker Memory Usage**

``` promql
container_memory_working_set_bytes / 1024 / 1024
```

**Flask Application Health**

``` promql
up{job="flask-app"}
```

**Flask Process Memory**

``` promql
process_resident_memory_bytes / 1024 / 1024
```

![Grafana Dashboard](screenshots/Grafana%20Dashboard.PNG)

## Part 8 --- Jenkins CI/CD Pipeline

Extended VisitOps with an automated CI/CD pipeline using Jenkins. The
pipeline automates Docker image building, application testing, code
quality analysis, security scanning, and deployment.

### Pipeline Workflow

``` text
GitHub Repository
       |
       v
    Jenkins
       |
       v
   Docker Build
       |
       v
 Automated Tests (Pytest)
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

1.  **Build:** Builds the Flask application Docker image.
2.  **Test:** Runs automated Python tests using Pytest.
3.  **SonarQube Analysis:** Performs static code analysis to identify
    code quality issues.
4.  **Security Scan:** Uses Trivy to scan the Docker image for known
    vulnerabilities.
5.  **Deploy:** Deploys the Redis and Flask services using Docker
    Compose.

Deployment command:

``` bash
docker compose up -d redis web
```

The Jenkins deployment used host port `5003` to avoid a port conflict
with the application already running on host port `5002`.

### Pipeline Verification

The recorded successful pipeline run showed:

-   Docker image build successful.
-   Automated tests passed (2/2).
-   SonarQube analysis successful.
-   Trivy vulnerability scan completed.
-   Redis and Flask deployment successful.
-   Application verified through the browser.

### SonarQube

SonarQube was integrated with Jenkins to perform automated static code
analysis.

-   Project key: `visitops`
-   Project name: `VisitOps`

### Trivy

Trivy was integrated into the Jenkins pipeline to scan the Docker image
for known security vulnerabilities. The scan completed and reported
findings for review. A successful scan execution does not mean the image
is vulnerability-free.

![Trivy Security Scan](screenshots/trivy-scan.PNG)

## Part 9 --- Security and Reliability Improvements

Additional improvements implemented in the project:

-   **Non-root application user:** Runs the Flask application using a
    dedicated non-root user.
-   **`.dockerignore`:** Excludes unnecessary files from the Docker
    build context.
-   **Docker HEALTHCHECK:** Checks application availability.
-   **Restart policies:** Configured restart behavior for application
    services.
-   **Trivy scanning:** Checks Docker images for known vulnerabilities.
-   **Automated testing:** Validates application behavior before
    deployment.

### Recorded Trivy Findings

Previously recorded scan results included:

-   Initial image (`visit-counter:v2`): 54 HIGH findings and 0 CRITICAL
    findings.
-   Updated image (`visit-counter:v3`): 53 findings remained after
    updating Debian packages.
-   A scan using `--ignore-unfixed` reported no fixable HIGH/CRITICAL
    findings.
-   An earlier Python package scan reported no vulnerabilities.

The Jenkins pipeline scan also reported vulnerabilities. These findings
should be reviewed and remediated where fixes are available.

## Part 10 --- AWS EC2 Deployment, Domain, and HTTPS

The VisitOps application was deployed to a dedicated AWS EC2 instance
running Amazon Linux 2023.

### Cloud Deployment Details

  Component                             Configuration
  ------------------------------------- -----------------------------------
  Cloud Provider                        AWS
  Compute                               Amazon EC2
  Operating System                      Amazon Linux 2023
  Application Container                 `shereenhasnain/visit-counter:v3`
  Redis Container                       `redis:7-alpine`
  Application Port (inside container)   `5000`
  Public Web Access                     HTTP / HTTPS
  Domain Provider                       DuckDNS
  Domain                                `visitops.duckdns.org`
  Reverse Proxy                         Nginx
  Secure Access                         HTTPS

### Deployment Steps Completed

-   Launched a separate EC2 instance for VisitOps.
-   Connected to the Linux server over SSH.
-   Updated the server packages and installed Docker Engine.
-   Enabled and started the Docker service.
-   Pulled the VisitOps application image from Docker Hub.
-   Created a dedicated Docker network for the application containers.
-   Started Redis as a separate container.
-   Started the Flask application container and connected it to Redis.
-   Verified that the application container was healthy and the visit
    counter responded.
-   Configured the domain `visitops.duckdns.org`.
-   Configured Nginx as the web entry point/reverse proxy.
-   Enabled HTTPS and verified access through the live domain.

### Live Deployment Verification

-   The application opens through the public domain.
-   The browser accesses the site using HTTPS.
-   The Flask application responds successfully.
-   The Redis-backed visit counter increments when the page is
    refreshed.

**Live Website:** <https://visitops.duckdns.org/>

### Live Website Screenshot

![VisitOps Live Website over HTTPS](screenshots/visitops-live-https.png)

## Local Application and Monitoring URLs

  Service                                     Local URL
  ------------------------------------------- -------------------------
  VisitOps Application (Compose)              `http://localhost:5002`
  VisitOps Application (Jenkins deployment)   `http://localhost:5003`
  Prometheus                                  `http://localhost:9090`
  Grafana                                     `http://localhost:3000`
  cAdvisor                                    `http://localhost:8083`
  Jenkins                                     `http://localhost:8082`
  SonarQube                                   `http://localhost:9000`

These URLs are for the local development environment and assume the
corresponding services are running.

## Run the Application Locally

### Prerequisites

-   Docker Desktop
-   Git

### Clone the Repository

``` bash
git clone https://github.com/Shereen0128/docker-task.git
cd docker-task
```

### Start the Services

``` bash
docker compose up -d --build
```

### Verify Running Containers

``` bash
docker compose ps
```

### View Logs

``` bash
docker compose logs
```

Open the application:

`http://localhost:5002`

## Automated Testing

The project includes automated tests using Pytest.

Tests verify:

-   Flask application HTTP response.
-   Redis visit counter functionality.
-   Correct interaction with the Redis counter.

The Jenkins pipeline executes the automated tests as part of the CI/CD
workflow.

**Latest recorded pipeline result:** 2 tests passed.

## Key Concepts Demonstrated

### Why copy `requirements.txt` before `app.py` in the Dockerfile?

Docker caches build layers. Dependencies usually do not change as
frequently as application code. Copying `requirements.txt` and
installing dependencies first allows Docker to reuse the dependency
layer when only application code changes, making subsequent builds
faster.

### How does Flask connect to Redis using the hostname `redis`?

Both services are connected to the same Docker network. Docker provides
internal DNS resolution, allowing Flask to use the Redis service name as
its hostname instead of a hardcoded IP address.

### What is the difference between `docker compose down` and `docker compose down -v`?

-   `docker compose down` removes containers and networks while
    preserving named volumes.
-   `docker compose down -v` also removes the Compose-managed named
    volumes.

### What is Prometheus?

Prometheus is an open-source monitoring and alerting toolkit that
collects and stores metrics as time-series data.

### What is Grafana?

Grafana is a visualization and monitoring platform used to create
dashboards from metrics collected by data sources such as Prometheus.

### What is cAdvisor?

cAdvisor collects resource usage and performance information about
running containers, including CPU and memory metrics.

### What is PromQL?

PromQL is Prometheus Query Language. It is used to query, filter, and
calculate metrics stored in Prometheus.

### What is Jenkins?

Jenkins is an automation server used to build CI/CD pipelines and
automate software development workflows.

### What is SonarQube?

SonarQube is a code quality and static analysis platform that helps
identify bugs, vulnerabilities, and code quality issues.

### What is Trivy?

Trivy is an open-source security scanner used to identify
vulnerabilities in container images, filesystems, and other software
artifacts.

### What is CI/CD?

Continuous Integration (CI) automates the process of integrating and
testing code changes. Continuous Delivery or Deployment (CD) automates
the process of preparing or deploying application releases.

## Learning Outcomes

Through this project, I gained hands-on experience with:

-   Building and managing Docker images and containers.
-   Creating custom Docker networks.
-   Managing persistent storage using Docker volumes.
-   Publishing images to Docker Hub.
-   Managing multi-container applications using Docker Compose.
-   Creating Jenkins CI/CD pipelines.
-   Running automated tests using Pytest.
-   Performing static code analysis using SonarQube.
-   Scanning container images using Trivy.
-   Monitoring application metrics using Prometheus.
-   Building Grafana monitoring dashboards.
-   Monitoring container resources using cAdvisor.
-   Deploying a containerized application to AWS EC2.
-   Configuring a domain and HTTPS access for a cloud-hosted
    application.
-   Troubleshooting Docker networking, ports, and deployment issues.

## Conclusion

VisitOps demonstrates a practical end-to-end DevOps workflow, starting
from Docker fundamentals and progressing to CI/CD automation, security
scanning, monitoring, and cloud deployment.

The project combines a Flask application and Redis with Docker, Docker
Compose, Jenkins, SonarQube, Trivy, Prometheus, Grafana, and cAdvisor.
It was ultimately deployed to AWS EC2 and made accessible through a
DuckDNS domain over HTTPS.

## Author

**Shereen Hasnain**

-   GitHub: [Shereen0128](https://github.com/Shereen0128)
-   Project Repository:
    [docker-task](https://github.com/Shereen0128/docker-task)
-   Docker Hub:
    [visit-counter](https://hub.docker.com/r/shereenhasnain/visit-counter)
-   Live Application:
    [visitops.duckdns.org](https://visitops.duckdns.org/)
