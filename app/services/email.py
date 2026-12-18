import resend
from fastapi.templating import Jinja2Templates
from app.core.config import settings


resend.api_key = settings.RESEND_API_KEY
MAIL_FROM = settings.MAIL_FROM

DOMAIN_URL = settings.DOMAIN_URL.rstrip("/")
FRONTEND_URL = settings.FRONTEND_URL.rstrip("/")

templates_dir = Jinja2Templates(directory="app/templates/emails")


async def send_confirmation_email_service(name: str, email: str, token: str):

    confirmation_url = f"{DOMAIN_URL}/auth/verify-email?token={token}"

    template = templates_dir.get_template("email_confirmation.html")
    html_content = template.render(
        name=name,
        confirmation_url=confirmation_url
    )

    await resend.Emails.send_async({
        "from": MAIL_FROM,
        "to": [email],
        "subject": "Confirm your Email!",
        "html": html_content
    })

    return True


async def send_password_reset_email_service(name: str, email: str, token: str):

    reset_url = f"{FRONTEND_URL}/?page=reset-password&token={token}"

    template = templates_dir.get_template("password_reset.html")
    html_content = template.render(
        name=name,
        reset_url=reset_url
    )

    await resend.Emails.send_async({
        "from": MAIL_FROM,
        "to": [email],
        "subject": "Reset Your Password!",
        "html": html_content
    })

    return True