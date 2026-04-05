import numpy as np

from embedding_service import get_embedding


HOTEL_DATA = {
    "hotel_101": {
        "hotel_name": "Sunrise Suites",
        "policies": [
            "Breakfast is served daily from 6:30 AM to 10:30 AM at the Sunrise Cafe.",
            "Standard check-out time is 11:00 AM.",
            "Complimentary high-speed Wi-Fi is available throughout the hotel.",
            "Complimentary parking is available for registered guests.",
        ],
    },
    "hotel_202": {
        "hotel_name": "Harbour Grand Hotel",
        "policies": [
            "Breakfast is served daily from 7:00 AM to 11:00 AM at Harbour Bistro on Level 2.",
            "Standard check-out time is 12:00 PM.",
            "Complimentary Wi-Fi is available in all guest rooms and public areas.",
            "Valet parking is available for a daily fee of $25.",
        ],
    },
}


def cosine_similarity(a: list[float], b: list[float]) -> float:
    a_np = np.array(a)
    b_np = np.array(b)
    return float(np.dot(a_np, b_np) / (np.linalg.norm(a_np) * np.linalg.norm(b_np)))


EMBEDDED_POLICIES = {}

for hotel_id, hotel in HOTEL_DATA.items():
    EMBEDDED_POLICIES[hotel_id] = []

    for policy_text in hotel["policies"]:
        embedding = get_embedding(policy_text)

        EMBEDDED_POLICIES[hotel_id].append({
            "text": policy_text,
            "embedding": embedding,
        })


def retrieve_policy_embedding(hotel_id: str, query: str) -> dict:
    if hotel_id not in EMBEDDED_POLICIES:
        return {
            "found": False,
            "text": None,
            "score": None,
        }

    query_embedding = get_embedding(query)

    best_score = -1.0
    best_text = None

    for item in EMBEDDED_POLICIES[hotel_id]:
        score = cosine_similarity(query_embedding, item["embedding"])

        if score > best_score:
            best_score = score
            best_text = item["text"]

    print("DEBUG embedding retrieval:", {
        "hotel_id": hotel_id,
        "query": query,
        "best_text": best_text,
        "best_score": best_score,
    })

    return {
        "found": best_text is not None,
        "text": best_text,
        "score": best_score,
    }