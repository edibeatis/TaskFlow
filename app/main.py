
import json
import logging

from fastapi import FastAPI
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response


# Logging ayarları
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger("taskflow")


# Prometheus metrikleri
REQUEST_COUNT = Counter(
    "taskflow_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

REQUEST_DURATION = Histogram(
    "taskflow_request_duration_seconds",
    "HTTP request duration in seconds",
    ["endpoint"]
)


# FastAPI uygulaması
app = FastAPI(
    title="TaskFlow API",
    description="A simple To-do List REST API",
    version="1.0.0"
)


# Görev veri modeli
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class Task(BaseModel):
    id: int
    title: str
    completed: bool = False


# Geçici görev listesi
tasks = []
next_task_id = 1


# HTTP isteklerini kaydetme ve ölçme
@app.middleware("http")
async def monitor_requests(request, call_next):
    import time

    start_time = time.time()
    endpoint = request.url.path

    try:
        response = await call_next(request)
        status = response.status_code

        if status >= 500:
            log_level = logging.ERROR
        elif status >= 400:
            log_level = logging.WARNING
        else:
            log_level = logging.INFO

        logger.log(
            log_level,
            json.dumps({
                "method": request.method,
                "endpoint": endpoint,
                "status": status
            })
        )

        REQUEST_COUNT.labels(
            request.method, endpoint, str(status)
        ).inc()

        REQUEST_DURATION.labels(endpoint).observe(
            time.time() - start_time
        )

        return response

    except Exception:
        logger.exception(
            "Unexpected error while processing request"
        )
        raise


# 1. Health check
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# 2. Görevleri listeleme
@app.get("/tasks")
def get_tasks():
    return tasks


# 3. Yeni görev oluşturma
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    global next_task_id

    new_task = Task(
        id=next_task_id,
        title=task.title
    )

    tasks.append(new_task)
    next_task_id += 1

    logger.info(f"New task created: {new_task.id}")

    return new_task


# 4. Prometheus metrikleri
@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )
