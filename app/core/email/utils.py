import aiosmtplib

from email.message import EmailMessage

from app.core.config import settings


async def send_email(
    recipient: str,
    subject: str,
    body: str,
) -> None:

    admin_email = settings.SMTP_USER

    message = EmailMessage()
    message["From"] = admin_email
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    await aiosmtplib.send(
        message,
        sender=admin_email,
        recipients=[recipient],
        hostname=settings.SMTP_HOST,
        port=settings.SMTP_PORT,
        start_tls=settings.SMTP_TLS,
    )
