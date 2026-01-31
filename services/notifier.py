"""Email notification service for new reviews."""

import logging
from email.message import EmailMessage

import aiosmtplib

from config import settings

logger = logging.getLogger(__name__)


async def send_new_review_email(
    author_name: str,
    rating: int,
    review_text: str,
    ai_response: str,
) -> bool:
    """Send an email notification about a new Google review.

    Returns True if the email was sent successfully.
    """
    if not all([settings.smtp_user, settings.smtp_password, settings.notify_email]):
        logger.warning("Email settings not configured – skipping notification")
        return False

    stars = "\u2605" * rating + "\u2606" * (5 - rating)

    body = (
        f"New Google Review for {settings.business_name}\n"
        f"{'=' * 50}\n\n"
        f"Reviewer: {author_name}\n"
        f"Rating:   {stars} ({rating}/5)\n\n"
        f"Review:\n{review_text or '(no text)'}\n\n"
        f"{'=' * 50}\n"
        f"Suggested Response:\n{ai_response or '(none generated)'}\n\n"
        f"Log in to the dashboard to approve or edit the response.\n"
    )

    msg = EmailMessage()
    msg["Subject"] = f"New {rating}-star review from {author_name} – {settings.business_name}"
    msg["From"] = settings.smtp_user
    msg["To"] = settings.notify_email
    msg.set_content(body)

    try:
        await aiosmtplib.send(
            msg,
            hostname=settings.smtp_host,
            port=settings.smtp_port,
            username=settings.smtp_user,
            password=settings.smtp_password,
            start_tls=True,
        )
        logger.info("Notification email sent for review by %s", author_name)
        return True
    except Exception:
        logger.exception("Failed to send notification email")
        return False
