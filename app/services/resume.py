import asyncio
import uuid
from io import BytesIO
from fastapi import HTTPException, UploadFile, status
from pypdf import PdfReader
from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession
from app.models.models import Resume, User

MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_PAGES = 10
MIN_TEXT_LENGTH = 200
MAX_FILENAME_LENGTH = 255


def _bad_request(detail: str) -> HTTPException:
    return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)


def clean_filename(filename: str | None) -> str:
    name = (filename or "").replace("\\", "/").split("/")[-1]
    name = "".join(ch for ch in name if ch.isprintable()).strip()
    return name[:MAX_FILENAME_LENGTH] or "resume.pdf"


async def validate_pdf_upload(file: UploadFile) -> bytes:
    pdf_bytes = await file.read(MAX_FILE_SIZE + 1)

    if not pdf_bytes:
        raise _bad_request("PDF file is empty.")

    if len(pdf_bytes) > MAX_FILE_SIZE:
        raise _bad_request("PDF file must not exceed 5 MB.")

    if not pdf_bytes.startswith(b"%PDF-"):
        raise _bad_request("Uploaded file is not a valid PDF.")

    return pdf_bytes


def extract_and_validate_pdf(pdf_bytes: bytes) -> str:
    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        if reader.is_encrypted and reader.decrypt("") == 0:
            raise _bad_request("Password-protected PDFs are not supported.")

        if len(reader.pages) > MAX_PAGES:
            raise _bad_request(f"PDF must not contain more than {MAX_PAGES} pages.")

        texts = [page.extract_text() or "" for page in reader.pages]
        full_text = "\n".join(texts).replace("\x00", "").strip()

        if len(full_text) < MIN_TEXT_LENGTH:
            raise _bad_request("This PDF contains no selectable text. Scanned PDFs are not supported.")

        return full_text

    except HTTPException:
        raise
    except Exception as e:
        raise _bad_request("Invalid or corrupted PDF file.") from e


async def upload_resume_service(file: UploadFile, session: AsyncSession, current_user: User) -> Resume:
    pdf_bytes = await validate_pdf_upload(file)
    extracted_text = await asyncio.to_thread(extract_and_validate_pdf, pdf_bytes)

    resume = Resume(
        user_id=current_user.id,
        filename=clean_filename(file.filename),
        text=extracted_text,
    )
    session.add(resume)
    await session.commit()
    await session.refresh(resume)
    return resume


async def get_owned_resume(resume_id: uuid.UUID, session: AsyncSession, current_user: User) -> Resume:
    result = await session.exec(
        select(Resume).where(Resume.id == resume_id, Resume.user_id == current_user.id)
    )
    resume = result.first()
    if not resume:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    return resume


async def list_resumes_service(session: AsyncSession, current_user: User) -> list[Resume]:
    result = await session.exec(
        select(Resume)
        .where(Resume.user_id == current_user.id)
        .order_by(col(Resume.created_at).desc())
    )
    return list(result.all())


async def delete_resume_service(resume_id: uuid.UUID, session: AsyncSession, current_user: User) -> None:
    resume = await get_owned_resume(resume_id, session, current_user)
    await session.delete(resume)
    await session.commit()