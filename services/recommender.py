# services/recommender.py

from core.logger import logger
from core.exceptions import IntentExtractionException


def extract_intent(context: str):

    logger.info(f"Extracting intent from context: {context}")

    context_lower = context.lower()

    categories = []

    # Simple rule-based intent detection
    if "laptop" in context_lower:
        categories.append("laptop")

    if "phone" in context_lower or "smartphone" in context_lower:
        categories.append("smartphone")

    if "headphones" in context_lower or "earbuds" in context_lower:
        categories.append("headphones")

    if "monitor" in context_lower:
        categories.append("monitor")

    if "keyboard" in context_lower:
        categories.append("keyboard")

    if "mouse" in context_lower:
        categories.append("mouse")

    # If no category detected → raise exception
    if not categories:
        logger.error("Intent extraction failed: No category detected")
        raise IntentExtractionException()

    # Build summary
    summary = f"User is looking for: {', '.join(categories)}"

    intent = {
        "categories": categories,
        "summary": summary
    }

    logger.info(f"Intent extracted successfully: {intent}")

    return intent