import uuid
from fastapi import APIRouter, UploadFile, status, Request
from app.core.database import SessionDP
from app.core.dependencies import CurrentUser
from app.schemas.schemas import ResumeRead, ResumeSummary
from app.services.resume import (
    delete_resume_service,
    get_owned_resume_service,
    list_resumes_service,
    upload_resume_service,
)

router = APIRouter(prefix="/resumes", tags=["Resumes"])


@router.post("", response_model=ResumeSummary, status_code=status.HTTP_201_CREATED)
async def upload_resume(file: UploadFile, current_user: CurrentUser, session: SessionDP, request: Request):
    result = await upload_resume_service(file=file, session=session, current_user=current_user, supabase=request.app.state.supabase)
    return result

@router.get("", response_model=list[ResumeSummary])
async def list_resumes(current_user: CurrentUser, session: SessionDP, request: Request):
    result = await list_resumes_service(session=session, current_user=current_user, supabase=request.app.state.supabase)
    return result

@router.get("/{resume_id}", response_model=ResumeRead)
async def get_resume(resume_id: uuid.UUID, request: Request, current_user: CurrentUser, session: SessionDP):
    result = await get_owned_resume_service(resume_id=resume_id, session=session, current_user=current_user, supabase=request.app.state.supabase)
    return result

@router.delete("/{resume_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_resume(resume_id: uuid.UUID, request: Request, current_user: CurrentUser, session: SessionDP):
    await delete_resume_service(resume_id=resume_id, session=session, current_user=current_user, supabase=request.app.state.supabase)