from semantic_retriever import score_similarity


HOTEL_DATA = {
    "hotel_101": {
        "policies": [
            "Breakfast is served daily from 6:30 AM to 10:30 AM at the Sunrise Cafe.",
            "Standard check-out time is 11:00 AM.",
            "Complimentary high-speed Wi-Fi is available throughout the hotel.",
            "Complimentary parking is available for registered guests.",
        ],
    }
}


def retrieve_policy_semantic(hotel_id: str, query: str):
    policies = HOTEL_DATA[hotel_id]["policies"]

    best_score = -1
    best_text = None

    for policy in policies:
        score = score_similarity(query, policy)

        if score > best_score:
            best_score = score
            best_text = policy

    print("DEBUG semantic:", {
        "query": query,
        "best_text": best_text,
        "score": best_score
    })

    return {
        "text": best_text,
        "score": best_score
    }