def build_recommendation_response(products):
    return {
        "status": "success",
        "recommendations": products,
        "count": len(products)
    }