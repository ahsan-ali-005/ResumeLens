from pydantic import EmailStr
from sqlmodel import select
from fastapi import HTTPException, status
from app.core.security import blacklist_token, create_token, create_signed_token, hash_password, verify_password, verify_token, verify_signed_token, consume_token_once
from app.models.models import User
from app.services.user import get_user_by_email
from sqlmodel.ext.asyncio.session import AsyncSession
from app.schemas.schemas import ChangePasswordRequest, ResetPasswordRequest
from app.tasks.email_tasks import send_confirmation_email_task, send_password_reset_email_task
from fastapi.responses import RedirectResponse
from app.core.config import settings

VERIFY_EMAIL_SALT = "email-verification"
PASSWORD_RESET_SALT = "password-reset"
RESET_TOKEN_MAX_AGE = 3600

async def register_user_service(data,session: AsyncSession):

    user = await get_user_by_email(email=data.email, session=session)
    if user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User Already Exists!")
    
    hashed_password = hash_password(data.password)

    user = User(
        name=data.name,
        email=data.email,
        password_hash=hashed_password
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)

    token = create_signed_token(email=data.email, salt=VERIFY_EMAIL_SALT)
    send_confirmation_email_task.delay(name=data.name, email=data.email, token=token)
    return {"message" : "Registration Successfull! Please Verify your Email!"}
    


async def login_user_service(email: str, password: str, session: AsyncSession):

    user = await get_user_by_email(email=email, session=session)

    if user and verify_password(plain_password=password, hashed_password=user.password_hash):
        if not user.is_verified:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Please Verify Your email first!")
            
        token = create_token({"sub": email, "ver": user.token_version})
        
        return {"message": "Login Success" ,"access_token": token, "token_type": "bearer"}

    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Wrong Email or password!")


async def logout_user_service(token):

    payload = await verify_token(token)
    await blacklist_token(token=token, exp=payload["exp"])
    return {"message" : "User Logout!"}


async def verify_email_service(token: str, session: AsyncSession):

    email = verify_signed_token(token=token, salt=VERIFY_EMAIL_SALT)
    user = await get_user_by_email(email=email, session=session)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User not Registered."
        )

    if user.is_verified:
        return RedirectResponse(
            url=f"{settings.FRONTEND_URL}/?verification=already_verified",
            status_code=status.HTTP_303_SEE_OTHER
        )

    user.is_verified = True
    await session.commit()

    return RedirectResponse(
        url=f"{settings.FRONTEND_URL}/?verification=success",
        status_code=status.HTTP_303_SEE_OTHER
    )


async def forgot_password_service(email: EmailStr, session: AsyncSession):

    user = await get_user_by_email(email=email, session=session)

    if user:
        token = create_signed_token(email=email, salt=PASSWORD_RESET_SALT)
        send_password_reset_email_task.delay(name=user.name, email=email, token=token)
        
    return {"message": "If an account exists for this email, a password reset link has been sent."}


async def password_reset_service(data: ResetPasswordRequest, session: AsyncSession):

    email = verify_signed_token(token=data.token, salt=PASSWORD_RESET_SALT, max_age=RESET_TOKEN_MAX_AGE)

    if not await consume_token_once(data.token, ttl=RESET_TOKEN_MAX_AGE):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This reset link has already been used."
        )

    user = await get_user_by_email(email=email, session=session)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="User not found."
        )

    user.password_hash = hash_password(data.new_password)
    session.add(user)
    await session.commit()
    await session.refresh(user)

    return {"message": "Password has been reset successfully."}



async def change_password_service(
    data: ChangePasswordRequest,
    current_user: User,
    session: AsyncSession,
    token: str
):
    user = await session.get(User, current_user.id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    if not verify_password(
        plain_password=data.current_password,
        hashed_password=user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect."
        )

    if verify_password(
        plain_password=data.new_password,
        hashed_password=user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password must be different from current password."
        )

    
    payload = await verify_token(token)
    user.password_hash = hash_password(data.new_password)
    user.token_version += 1

    session.add(user)
    await session.commit()

    await blacklist_token(token=token, exp=payload["exp"])

    return {"message": "Password changed successfully. Please login again."}