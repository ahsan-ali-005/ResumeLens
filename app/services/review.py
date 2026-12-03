import uuid, logging
from fastapi import HTTPException, UploadFile, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from app.models.models import Resume, Review, ReviewStatus, User
from app.schemas.schemas import ParsedResume, ReviewRead, ReviewResult, ReviewSummary
from app.services.resume import upload_resume_service
from app.services.llm import (
    resume_parse_service,
    resume_review_service,
)


logger = logging.getLogger(__name__)


def calculate_overall_score(review: ReviewResult) -> float:
    scores = [
        section.score
        for section in review.section_feedback
    ]
    if not scores:
        return 0.0
    
    return round(sum(scores) / len(scores), 2)


async def _generate_and_save_review(resume: Resume, parsed_resume: ParsedResume, target_job: str, job_description: str, session: AsyncSession) -> Review:

    review = Review(
        resume_id=resume.id,
        target_job=target_job,
        job_description=job_description,
        status=ReviewStatus.PENDING.value,
    )

    session.add(review)
    await session.commit()
    await session.refresh(review)

    review_id = review.id

    try:
        review_result = await resume_review_service(
            parsed_resume=parsed_resume,
            target_job=target_job,
            job_description=job_description,
        )

        overall_score = calculate_overall_score(review_result)
        review.details = review_result.model_dump(mode="json")
        review.overall_score = overall_score
        review.status = ReviewStatus.DONE.value

        await session.commit()
        await session.refresh(review)

        return review

    except Exception as e:
        logger.exception("Resume review generation failed")
        await session.rollback()

        failed_review = await session.get(Review, review_id)

        if failed_review:
            failed_review.status = ReviewStatus.FAILED.value
            failed_review.error = "Review generation failed. Please try again."
            await session.commit()

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to generate resume review.",
        ) from e




async def process_resume_review_service(file: UploadFile, target_job: str, job_description: str, session: AsyncSession, current_user: User, supabase):

    resume = await upload_resume_service(
        file=file,
        session=session,
        current_user=current_user,
        supabase=supabase
    )

    parsed_resume = await resume_parse_service(
        resume_text=resume.text
    )

    resume.parsed_data = parsed_resume.model_dump(mode="json")

    session.add(resume)
    await session.commit()
    await session.refresh(resume)

    return await _generate_and_save_review(
    resume=resume,
    parsed_resume=parsed_resume,
    target_job=target_job,
    job_description=job_description,
    session=session
    )



async def existing_resume_review_service(resume_id: uuid.UUID, target_job: str, job_description: str, session: AsyncSession, current_user: User) -> Review:

    result = await session.exec(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
    )
    resume = result.first()

    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found."
        )

    if not resume.parsed_data:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Resume has not been parsed yet."
        )

    parsed_resume = ParsedResume.model_validate(resume.parsed_data)

    return await _generate_and_save_review(
    resume=resume,
    parsed_resume=parsed_resume,
    target_job=target_job,
    job_description=job_description,
    session=session
    )



async def get_resume_reviews_service(resume_id: uuid.UUID, session: AsyncSession, current_user: User) -> list[ReviewSummary]:

    result = await session.exec(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
    )
    resume = result.first()

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    result = await session.exec(
        select(Review)
        .where(Review.resume_id == resume_id)
        .order_by(Review.created_at.desc())
    )

    reviews = result.all()

    return [
        ReviewSummary.model_validate(review)
        for review in reviews
    ]



async def get_review_details_service(review_id: uuid.UUID, session: AsyncSession, current_user: User) -> ReviewRead:

    result = await session.exec(
        select(Review)
        .join(Resume)
        .where(
            Review.id == review_id,
            Resume.user_id == current_user.id,
        )
    )

    review = result.first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found.",
        )

    return ReviewRead.model_validate(review)
