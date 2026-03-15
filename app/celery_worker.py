from celery import Celery
from app.config import REDIS_URL

celery_app = Celery("worker", broker=REDIS_URL, backend=REDIS_URL, include=["app.tasks.example_task"])
celery_app.conf.update(task_track_started=True, task_serializer="json", result_serializer="json")