def check_vagueness(query: str):

    query = query.lower()

    # If query is very short
    if len(query.split()) < 3:
        return {
            "type": "followup",
            "questions": [
                "Can you describe what type of product you need?",
                "What is your approximate budget?",
                "What will you use it for?"
            ]
        }

    # Laptop questions
    if "laptop" in query and "budget" not in query:
        return {
            "type": "followup",
            "questions": [
                "What is your budget for the laptop?",
                "Do you prefer Windows or Mac?",
                "Will you use it for coding, gaming, or general work?"
            ]
        }

    # Headphone questions
    if "headphone" in query and "budget" not in query:
        return {
            "type": "followup",
            "questions": [
                "What is your budget for the headphones?",
                "Do you prefer wired or wireless?",
                "Will you use them for gym, music, or gaming?"
            ]
        }

    return {
        "type": "clear"
    }