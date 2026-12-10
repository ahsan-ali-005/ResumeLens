from sqlalchemy import func
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from app.models.models import Resume, Review


async def get_dashboard_summary_service(
    current_user_id,
    session: AsyncSession,
):
    # Total resumes
    resume_result = await session.exec(
        select(func.count(Resume.id)).where(
            Resume.user_id == current_user_id
        )
    )
    total_resumes = resume_result.one()

    # Total reviews belonging to this user
    review_result = await session.exec(
        select(func.count(Review.id))
        .join(Resume, Review.resume_id == Resume.id)
        .where(Resume.user_id == current_user_id)
    )
    total_reviews = review_result.one()

    # Average score of completed reviews only
    average_result = await session.exec(
        select(func.avg(Review.overall_score))
        .join(Resume, Review.resume_id == Resume.id)
        .where(
            Resume.user_id == current_user_id,
            Review.status == "done",
            Review.overall_score.is_not(None),
        )
    )
    average_score = average_result.one()

    # Latest 5 reviews
    recent_result = await session.exec(
        select(Review, Resume.filename)
        .join(Resume, Review.resume_id == Resume.id)
        .where(Resume.user_id == current_user_id)
        .order_by(Review.created_at.desc())
        .limit(5)
    )

    recent_reviews = []

    for review, filename in recent_result.all():
        recent_reviews.append({
            "id": str(review.id),
            "resume_id": str(review.resume_id),
            "resume_filename": filename,
            "target_job": review.target_job,
            "status": review.status,
            "overall_score": review.overall_score,
            "created_at": review.created_at,
        })

    return {
        "total_resumes": total_resumes,
        "total_reviews": total_reviews,
        "average_score": (
            round(float(average_score), 2)
            if average_score is not None
            else None
        ),
        "recent_reviews": recent_reviews,
    }
