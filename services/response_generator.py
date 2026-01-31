"""Generate AI-powered review response suggestions using Claude."""

import logging

import anthropic

from config import settings

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """\
You are a professional and friendly customer service representative for \
{business_name}. Your job is to write thoughtful, genuine responses to \
Google Business reviews.

Guidelines:
- Be warm and professional
- Thank the reviewer by name
- For positive reviews (4-5 stars): express gratitude, highlight what they \
  enjoyed, invite them back
- For neutral reviews (3 stars): thank them, acknowledge their feedback, \
  mention any improvements being made
- For negative reviews (1-2 stars): apologise sincerely, acknowledge their \
  specific concerns, offer to make it right, provide a way to follow up
- Keep responses concise (2-4 sentences)
- Never be defensive or dismissive
- Sound human, not robotic
"""


async def generate_response(
    author_name: str, rating: int, review_text: str
) -> str:
    """Generate a suggested response for a review using Claude.

    Returns the suggested response text, or an empty string if generation
    fails or the API key is not configured.
    """
    if not settings.anthropic_api_key:
        logger.warning("Anthropic API key not configured – skipping response generation")
        return ""

    if not review_text.strip():
        return _simple_response(author_name, rating)

    system = SYSTEM_PROMPT.format(business_name=settings.business_name)
    user_msg = (
        f"Review by {author_name} ({rating}/5 stars):\n"
        f'"{review_text}"\n\n'
        "Write a response to this review."
    )

    try:
        client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)
        message = await client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            system=system,
            messages=[{"role": "user", "content": user_msg}],
        )
        return message.content[0].text
    except Exception:
        logger.exception("Failed to generate AI response")
        return ""


def _simple_response(author_name: str, rating: int) -> str:
    """Fallback response when the review has no text."""
    if rating >= 4:
        return (
            f"Thank you for your {rating}-star review, {author_name}! "
            "We appreciate your support and look forward to seeing you again."
        )
    if rating == 3:
        return (
            f"Thank you for your feedback, {author_name}. "
            "We're always working to improve and hope to exceed your "
            "expectations next time."
        )
    return (
        f"Thank you for taking the time to leave a review, {author_name}. "
        "We're sorry we didn't meet your expectations. Please reach out to "
        "us directly so we can make things right."
    )
