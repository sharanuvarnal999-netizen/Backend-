def generate_explanation(product, intent):
    reasons = []

    if "budget" in intent:
        reasons.append("within your budget")

    if product.get("rating", 0) >= 4:
        reasons.append("highly rated")

    if intent.get("category"):
        reasons.append(f"good {intent['category']} option")

    return ", ".join(reasons)