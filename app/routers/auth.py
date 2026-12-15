from fastapi import Depends, FastAPI, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from app.core.database import SessionDP
from app.schemas.schemas import ChangePasswordRequest, CreateUser, ForgotPasswordRequest, ResetPasswordRequest, UserRead
from app.core.dependencies import CurrentUser, oauth2_scheme
from app.services.auth import change_password_service, forgot_password_service, login_user_service, logout_user_service, register_user_service, verify_email_service, password_reset_service



router = APIRouter(prefix="/auth" , tags=["Authentication"])


@router.get("/me", response_model=UserRead)
async def read_me(current_user: CurrentUser):
    return current_user


@router.post("/register")
async def register_user(data: CreateUser, session: SessionDP):
    result = await register_user_service(data, session)
    return result


@router.post("/login")
async def login_user(session: SessionDP , user_data: OAuth2PasswordRequestForm = Depends()):
    result = await login_user_service(email=user_data.username, password=user_data.password, session=session)
    return result


@router.post("/logout")
async def logout_user(token : str = Depends(oauth2_scheme)):
    result = await logout_user_service(token)
    return result


@router.post("/change-password")
async def change_password(data: ChangePasswordRequest, current_user: CurrentUser, session: SessionDP, token: str = Depends(oauth2_scheme)):
    result = await change_password_service(data=data, current_user=current_user, session=session, token=token)
    return result


@router.get("/verify-email")
async def verify_email(token : str, session: SessionDP):
    result = await verify_email_service(token=token, session=session)
    return result


@router.post("/forgot-password")
async def forgot_password(data: ForgotPasswordRequest, session: SessionDP):
    result = await forgot_password_service(data.email, session)
    return result


@router.post("/reset-password")
async def reset_password(data: ResetPasswordRequest, session: SessionDP):
    return await password_reset_service(data, session)