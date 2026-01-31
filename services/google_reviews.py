"""Fetch reviews from Google Places API."""

import logging

import httpx

from config import settings

logger = logging.getLogger(__name__)

PLACES_DETAILS_URL = "https://maps.googleapis.com/maps/api/place/details/json"


async def fetch_reviews() -> list[dict]:
    """Fetch the latest reviews for the configured Google Place ID.

    Uses the Google Places API (Place Details) to retrieve up to 5 of the
    most recent reviews.  The ``reviews`` field is requested via the
    ``fields`` parameter so that only review-related data is returned,
    keeping the response (and billing) minimal.

    Returns a list of review dicts straight from the API, each containing
    keys like ``author_name``, ``rating``, ``text``, ``time``, etc.
    """
    if not settings.google_api_key or not settings.google_place_id:
        logger.warning("Google API key or Place ID not configured")
        return []

    params = {
        "place_id": settings.google_place_id,
        "fields": "reviews",
        "key": settings.google_api_key,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(PLACES_DETAILS_URL, params=params)
        resp.raise_for_status()
        data = resp.json()

    if data.get("status") != "OK":
        logger.error("Google Places API error: %s", data.get("status"))
        return []

    reviews = data.get("result", {}).get("reviews", [])
    logger.info("Fetched %d reviews from Google Places API", len(reviews))
    return reviews


def parse_review(raw: dict) -> dict:
    """Normalise a raw Google Places review dict into our internal format."""
    return {
        "google_review_id": f"{raw.get('author_name', '')}_{raw.get('time', '')}",
        "author_name": raw.get("author_name", "Anonymous"),
        "author_photo_url": raw.get("profile_photo_url", ""),
        "rating": raw.get("rating", 0),
        "text": raw.get("text", ""),
        "published_at": str(raw.get("time", "")),
        "relative_time": raw.get("relative_time_description", ""),
        "language": raw.get("language", "en"),
    }
