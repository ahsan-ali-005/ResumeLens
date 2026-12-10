import asyncio
from app.core.celery import celery_app
from app.core.database import engine
from app.services.review import process_resume_review_task_service


async def run_review_task(resume_id: str, review_id: str):
    try:
        return await process_resume_review_task_service(
            resume_id=resume_id,
            review_id=review_id,
        )
    finally:
        # Close pooled connections before this event loop ends.
        await engine.dispose()


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def process_resume_review_task(self, resume_id: str, review_id: str):
    try:
        return asyncio.run(
            run_review_task(
                resume_id=resume_id,
                review_id=review_id,
            )
        )

    except Exception as exc:
        raise self.retry(exc=exc)