from app.core.celery import celery_app
from asgiref.sync import async_to_sync
from app.services.review import process_resume_review_task_service


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def process_resume_review_task(self, resume_id: str, review_id: str):
    try:
        sync_send = async_to_sync(process_resume_review_task_service)
        return sync_send(resume_id=resume_id, review_id=review_id)
    
    except Exception as exc:
        raise self.retry(exc=exc)