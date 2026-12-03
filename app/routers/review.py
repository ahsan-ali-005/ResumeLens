import uuid
from fastapi import Request, UploadFile, status, APIRouter, File, Form
from app.core.database import SessionDP
from app.core.dependencies import CurrentUser
from app.schemas.schemas import ReviewRead, ReviewSummary
from app.services.review import (
    existing_resume_review_service,
    get_resume_reviews_service,
    get_review_details_service,
    process_resume_review_service,
)


router = APIRouter(prefix="/review", tags=["Review"])


@router.post("/new", status_code=status.HTTP_201_CREATED)
async def process_resume_review(current_user: CurrentUser, session: SessionDP, request: Request, file: UploadFile = File(...), target_job: str = Form(...), job_description: str = Form(...)):
    result = await process_resume_review_service(
        file=file,
        target_job=target_job,
        job_description=job_description,
        current_user=current_user,
        session=session,
        supabase=request.app.state.supabase
    )

    return result



@router.post("/{resume_id}", status_code=status.HTTP_201_CREATED)
async def existing_resume_review(current_user: CurrentUser, session: SessionDP, resume_id: uuid.UUID, target_job: str = Form(...), job_description: str = Form(...)):
    result = await existing_resume_review_service(
        resume_id=resume_id,
        target_job=target_job,
        job_description=job_description,
        current_user=current_user,
        session=session
    )

    return result


@router.get("/{resume_id}/reviews", response_model=list[ReviewSummary])
async def get_resume_reviews(resume_id: uuid.UUID, current_user: CurrentUser, session: SessionDP):
    result = await get_resume_reviews_service(
        resume_id=resume_id,
        session=session,
        current_user=current_user,
    )

    return result


@router.get("/{review_id}", response_model=ReviewRead)
async def get_review_details(review_id: uuid.UUID, current_user: CurrentUser, session: SessionDP):
    result = await get_review_details_service(
        review_id=review_id,
        session=session,
        current_user=current_user,
    )
    
    return result