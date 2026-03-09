from fastapi import APIRouter
from models.schemas import QueryRequest
from services.vagueness import check_vagueness
from services.recommender import extract_intent
from services.products import fetch_products

router = APIRouter()

@router.post("/query")
async def query_handler(data: QueryRequest):

    user_message = data.user_message

    # Tier 1 AI → vagueness check
    result = check_vagueness(user_message)

    if result["type"] == "followup":
        return result

    # Tier 2 AI → extract intent
    intent = extract_intent(user_message)

    # Fetch products
    products = fetch_products(intent)

    return {
        "type": "recommendations",
        "summary": intent["summary"],
        "categories": products
    }