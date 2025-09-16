from src.common.utils.email import EmailSender
from src.config.settings import (
    MAILTRAP_HOST,
    MAILTRAP_PASS,
    MAILTRAP_PORT,
    MAILTRAP_USER,
)


def get_email_sender():
    return EmailSender(
        host=MAILTRAP_HOST,
        port=MAILTRAP_PORT,
        username=MAILTRAP_USER,
        password=MAILTRAP_PASS,
    )
