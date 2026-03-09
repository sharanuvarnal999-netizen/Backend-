# routes/query.py

from fastapi import APIRouter

from models.schemas import QueryRequest
from services.vagueness import check_vagueness
from services.recommender import extract_intent
from services.products import fetch_products

from core.session_store import sessions
from core.logger import logger
from core.exceptions import APIException


router = APIRouter()


@router.post("/query")
async def query_handler(data: QueryRequest):

    session_id = data.session_id
    user_message = data.user_message

    logger.info(f"User Query Received | session={session_id} | message={user_message}")

    try:

        # -----------------------------
        # Create session if not exists
        # -----------------------------
        if session_id not in sessions:
            sessions[session_id] = []
            logger.info(f"New session created: {session_id}")

        # -----------------------------
        # Store message
        # -----------------------------
        sessions[session_id].append(user_message)

        # -----------------------------
        # Build conversation context
        # -----------------------------
        context = " ".join(sessions[session_id])

        logger.info(f"Session Context: {context}")

        # -----------------------------
        # Vagueness detection
        # -----------------------------
        result = check_vagueness(context)

        if result["type"] == "followup":
            logger.info("Query is vague → sending follow-up questions")
            return result

        # -----------------------------
        # Intent extraction
        # -----------------------------
        intent = extract_intent(context)

        logger.info(f"Extracted Intent: {intent}")

        # -----------------------------
        # Fetch products
        # -----------------------------
        products = fetch_products(intent)

        logger.info("Products fetched successfully")

        return {
            "type": "recommendations",
            "summary": intent["summary"],
            "categories": products
        }

    except APIException as e:
        # Pass custom errors to global handler
        logger.error(f"API Exception | {e.code} | {e.message}")
        raise e

    except Exception as e:
        # Catch unexpected errors
        logger.error(f"Unexpected error in query route: {str(e)}")
        raise