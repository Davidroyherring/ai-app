import os, time
from celery import Celery

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
celery_app = Celery("ai_app", broker=redis_url, backend=redis_url)

@celery_app.task
def process_document(document_id: str):
    time.sleep(3)  # simulate slow work
    return {"status": "processed", "id": document_id}
