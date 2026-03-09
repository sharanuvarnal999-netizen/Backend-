import requests
import os
from dotenv import load_dotenv

from core.logger import logger
from core.exceptions import ProductSearchException

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")


def fetch_products(intent):

    categories = intent["categories"]
    results = []

    for category in categories:

        logger.info(f"Fetching products for category: {category}")

        params = {
            "engine": "google_shopping",
            "q": category,
            "api_key": SERPAPI_KEY,
            "hl": "en",
            "gl": "in",
            "num": 5
        }

        try:

            response = requests.get(
                "https://serpapi.com/search",
                params=params,
                timeout=10
            )

            # Check API response
            if response.status_code != 200:
                logger.error(f"SerpAPI returned status {response.status_code}")
                raise ProductSearchException()

            data = response.json()

        except requests.exceptions.RequestException as e:

            logger.error(f"SerpAPI request failed: {e}")
            raise ProductSearchException()

        products = []

        for item in data.get("shopping_results", [])[:5]:

            products.append({
                "title": item.get("title"),
                "price": item.get("price"),
                "rating": item.get("rating"),
                "reviews": item.get("reviews"),
                "source": item.get("source"),
                "link": item.get("product_link"),
                "thumbnail": item.get("thumbnail")
            })

        # Simple ranking (top 3)
        ranked_products = products[:3]

        logger.info(f"Top {len(ranked_products)} products selected for {category}")

        results.append({
            "name": category,
            "why_needed": f"{category} is useful for the user's requirement.",
            "budget_allocation": "Varies",
            "products": ranked_products
        })

    return results