import redis
from rq import Queue

from app.core.config import settings

redis_conn = redis.from_url(settings.REDIS_URL)
default_queue = Queue("default", connection=redis_conn)


def enqueue_parse_resume(candidate_id: int, job_id: int | None = None):
    from app.workers import tasks  # local import to avoid circulars

    default_queue.enqueue(tasks.parse_resume_task, candidate_id, job_id)


def enqueue_parse_jd(job_id: int):
    from app.workers import tasks

    default_queue.enqueue(tasks.parse_jd_task, job_id)
