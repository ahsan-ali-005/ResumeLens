from fastapi import APIRouter
from app.core.dependencies import CurrentUser
from app.core.database import SessionDP
from app.schemas.schemas import DashboardSummary
from app.services.dashboard import get_dashboard_summary_service


router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary", response_model=DashboardSummary)
async def get_dashboard_summary(
    current_user: CurrentUser,
    session: SessionDP,
):
    return await get_dashboard_summary_service(
        current_user_id=current_user.id,
        session=session,
    )