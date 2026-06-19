def detect_persona(message):

    text = message.lower()

    technical_keywords = [
        "api",
        "error",
        "logs",
        "authentication",
        "configuration"
    ]

    frustrated_keywords = [
        "frustrated",
        "nothing works",
        "angry",
        "worst",
        "urgent"
    ]

    executive_keywords = [
        "business",
        "impact",
        "operations",
        "timeline",
        "revenue"
    ]

    if any(word in text for word in technical_keywords):
        return "Technical Expert"

    if any(word in text for word in frustrated_keywords):
        return "Frustrated User"

    if any(word in text for word in executive_keywords):
        return "Business Executive"

    return "Frustrated User"