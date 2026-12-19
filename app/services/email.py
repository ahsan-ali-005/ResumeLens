import httpx
from fastapi.templating import Jinja2Templates
from app.core.config import settings

MAIL_FROM = settings.MAIL_FROM
DOMAIN_URL = settings.DOMAIN_URL.rstrip("/")
FRONTEND_URL = settings.FRONTEND_URL.rstrip("/")

templates_dir = Jinja2Templates(directory="app/templates/emails")


async def _send_brevo_email(to_email: str, subject: str, html_content: str) -> bool:
    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.post(
            "https://api.brevo.com/v3/smtp/email",
            headers={
                "api-key": settings.BREVO_API_KEY,
                "Content-Type": "application/json",
                "accept": "application/json",
            },
            json={
                "sender": {"name": "ResumeLens", "email": MAIL_FROM},
                "to": [{"email": to_email}],
                "subject": subject,
                "htmlContent": html_content,
            },
        )
        response.raise_for_status()
    return True


async def send_confirmation_email_service(name: str, email: str, token: str):
    confirmation_url = f"{DOMAIN_URL}/auth/verify-email?token={token}"
    template = templates_dir.get_template("email_confirmation.html")
    html_content = template.render(name=name, confirmation_url=confirmation_url)

    return await _send_brevo_email(
        to_email=email,
        subject="Confirm your Email!",
        html_content=html_content,
    )


async def send_password_reset_email_service(name: str, email: str, token: str):
    reset_url = f"{FRONTEND_URL}/?page=reset-password&token={token}"
    template = templates_dir.get_template("password_reset.html")
    html_content = template.render(name=name, reset_url=reset_url)

    return await _send_brevo_email(
        to_email=email,
        subject="Reset Your Password!",
        html_content=html_content,
    )