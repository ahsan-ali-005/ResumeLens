import asyncio
from io import BytesIO
from typing import Annotated
from pypdf import PdfReader
from fastapi import UploadFile, File, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import Resume, User


MAX_FILE_SIZE = 5 * 1024 * 1024


async def validate_pdf_upload(file: UploadFile) -> bytes:
    pdf_bytes = await file.read(MAX_FILE_SIZE + 1)

    if not pdf_bytes:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="PDF file is empty."
        )

    if len(pdf_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="PDF file must not exceed 5 MB."
        )

    if not pdf_bytes.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is not a valid PDF."
        )

    return pdf_bytes


def extract_and_validate_pdf(pdf_bytes: bytes) -> str:
    try:
        reader = PdfReader(BytesIO(pdf_bytes))

        if reader.is_encrypted:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password-protected PDFs are not supported."
            )

        if len(reader.pages) > 10:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="PDF must not contain more than 10 pages."
            )

        texts = []
        for page in reader.pages:
            texts.append(page.extract_text() or "")

        full_text = "\n".join(texts)
        full_text = full_text.replace("\x00", "").strip()

        if len(full_text) < 200:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="This PDF contains no selectable text. Scanned PDFs are not supported."
            )

        return full_text

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or corrupted PDF file."
        ) from e


async def upload_resume_service(file : Annotated[UploadFile, File()], session: AsyncSession, current_user : User) -> Resume:
    
    pdf_bytes = await validate_pdf_upload(file)
    extracted_text = await asyncio.to_thread(
        extract_and_validate_pdf,
        pdf_bytes
    )

    resume = Resume(filename=file.filename, text=extracted_text, user_id=current_user.id)
    session.add(resume)
    await session.commit()
    await session.refresh(resume)

    return resume