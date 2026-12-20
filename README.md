
# TaskFlow – To-Do List REST API

TaskFlow is a simple RESTful To-Do List API built with Python and FastAPI. The project demonstrates containerization, automated testing, CI/CD integration, and application monitoring.

## Features

- Create new tasks.
- Retrieve all tasks.
- Health check endpoint.
- HTTP request monitoring with Prometheus metrics.
- Docker containerization.
- Automated testing with GitHub Actions.
- Monitoring dashboard with Grafana.

## Technologies Used

- Python
- FastAPI
- Pytest
- Docker
- Docker Compose
- GitHub Actions
- Prometheus
- Grafana

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks application health |
| GET | `/tasks` | Retrieves all tasks |
| POST | `/tasks` | Creates a new task |
| GET | `/metrics` | Exposes Prometheus metrics |

### Create a Task

Example request:

```json
{
  "title": "Complete TaskFlow project"
}
```

Example response:

```json
{
  "id": 1,
  "title": "Complete TaskFlow project",
  "completed": false
}
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/edibeatis/TaskFlow.git
cd TaskFlow
```

### 2. Build and run with Docker Compose

```bash
docker compose up -d --build
```

### 3. Access the services

- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Monitoring

Prometheus collects application metrics from the `/metrics` endpoint.

Grafana visualizes the collected metrics through a monitoring dashboard.

The dashboard includes:

- Total HTTP Requests
- Average Response Time

## Automated Testing and CI/CD

GitHub Actions automatically runs the CI pipeline when code is pushed to the main branch or a pull request is created.

The pipeline includes:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Automated tests with Pytest.
5. Docker image build.

## Running Tests Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
python -m pytest -v
```

## Project Structure

```text
TaskFlow/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   └── main.py
├── monitoring/
│   └── prometheus.yml
├── tests/
│   └── test_main.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Limitations

Task data is currently stored in memory. Therefore, tasks are reset when the application restarts. A persistent database can be integrated in a future version.

## Author

Developed as an academic term project.
## Architecture

```mermaid
flowchart TD
    Client["User / Client"] -->|"HTTP requests"| API["FastAPI TaskFlow API"]
    API --> Health["GET /health"]
    API --> Tasks["GET /tasks, POST /tasks"]
    API --> Metrics["GET /metrics"]
    Prometheus["Prometheus"] -->|"scrapes metrics"| Metrics
    Grafana["Grafana Dashboard"] -->|"queries metrics"| Prometheus
    Compose["Docker Compose"] -.-> API
    Compose -.-> Prometheus
    Compose -.-> Grafana
    GitHub["GitHub Repository"] --> Actions["GitHub Actions CI"]
    Actions --> Tests["Pytest"]
    Actions --> Build["Docker Image Build"]
   
    ## Configuration Files

- `Dockerfile`: Defines how the TaskFlow API Docker image is built.
- `docker-compose.yml`: Defines and runs the TaskFlow, Prometheus, and Grafana services.
- `monitoring/prometheus.yml`: Configures Prometheus to collect metrics from the TaskFlow API every 5 seconds.
- `.github/workflows/ci.yml`: Defines the GitHub Actions workflow that installs dependencies, runs tests, and builds the Docker image.
- `requirements.txt`: Lists the Python dependencies required by the project.

## Design Decisions

Docker was selected to provide a consistent and portable application environment. GitHub Actions was chosen to automate testing and Docker image building whenever code changes are pushed. Prometheus and Grafana were selected to collect, monitor, and visualize application performance metrics.

## Limitations

TaskFlow currently stores tasks in memory. Therefore, task data is reset when the application restarts. Persistent database storage can be added in a future version.