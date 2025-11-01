"""
Email utility functions
"""
from typing import List
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from pydantic import EmailStr
from app.core.config import settings

conf = ConnectionConfig(
    MAIL_USERNAME=settings.SMTP_USER,
    MAIL_PASSWORD=settings.SMTP_PASSWORD,
    MAIL_FROM=settings.EMAILS_FROM_EMAIL,
    MAIL_PORT=settings.SMTP_PORT,
    MAIL_SERVER=settings.SMTP_HOST,
    MAIL_TLS=True,
    MAIL_SSL=False,
    USE_CREDENTIALS=True
)

async def send_email(
    email_to: str,
    subject_template: str,
    html_template: str,
) -> None:
    """
    Send email to user
    """
    message = MessageSchema(
        subject=subject_template,
        recipients=[email_to],
        body=html_template,
        subtype="html"
    )
    
    fm = FastMail(conf)
    await fm.send_message(message)

async def send_test_email(email_to: EmailStr) -> None:
    """
    Test email sending
    """
    subject = f"{settings.PROJECT_NAME} - Test email"
    html_template = """
        <p>Test email from {project_name}</p>
    """.format(
        project_name=settings.PROJECT_NAME
    )
    
    await send_email(email_to=email_to, subject_template=subject, html_template=html_template)

async def send_reset_password_email(email_to: EmailStr, token: str) -> None:
    """
    Send reset password email
    """
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery"
    
    html_template = """
        <p>Password reset for {project_name}</p>
        <p>Click the link below to reset your password:</p>
        <p>
            <a href="{link}">{link}</a>
        </p>
    """.format(
        project_name=project_name,
        link=f"{settings.SERVER_HOST}/reset-password?token={token}"
    )
    
    await send_email(email_to=email_to, subject_template=subject, html_template=html_template)