from fastapi import APIRouter, File, UploadFile
from app.core.database import SessionDP
from app.core.dependencies import CurrentUser
from app.schemas.schemas import ResumeSummary
from app.services.resume import extract_and_validate_pdf, upload_resume_service, validate_pdf_upload





router = APIRouter(prefix="/resumes", tags=["Resumes"])


@router.post("/", response_model=ResumeSummary)
async def upload_resume(file: UploadFile, current_user: CurrentUser, session : SessionDP):
    result = await upload_resume_service(file=file, session=session, current_user=current_user)
    return result