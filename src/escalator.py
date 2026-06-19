def should_escalate(query):

    sensitive_words = [
        "refund",
        "billing",
        "legal",
        "account deletion"
    ]

    query = query.lower()

    for word in sensitive_words:

        if word in query:
            return True

    return False