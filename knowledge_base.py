import re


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


STOPWORDS = {
    "what", "when", "is", "the", "a", "an", "do", "you", "have", "how",
    "much", "can", "i", "we", "at", "of", "to", "in", "for", "are",
    "my", "your", "please", "where"
}

SYNONYMS = {
    "internet": "wifi",
    "wireless": "wifi",
    "morning": "breakfast",
    "food": "breakfast",
    "vehicle": "parking",
}


def normalize_text(text: str) -> list[str]:
    text = text.lower()

    # phrase normalization first
    text = text.replace("wi-fi", "wifi")
    text = text.replace("check-out", "checkout")
    text = text.replace("check out", "checkout")
    text = text.replace("leave my car", "parking")
    text = text.replace("park my car", "parking")
    text = text.replace("parking my car", "parking")
    text = text.replace("morning meal", "breakfast")

    tokens = re.findall(r"[a-z0-9]+", text)
    tokens = [SYNONYMS.get(t, t) for t in tokens]
    return [t for t in tokens if t not in STOPWORDS]


def keyword_score(query: str, policy_text: str) -> float:
    query_tokens = set(normalize_text(query))
    policy_tokens = set(normalize_text(policy_text))

    if not query_tokens or not policy_tokens:
        return 0.0

    overlap = query_tokens.intersection(policy_tokens)
    return len(overlap) / len(query_tokens)


def get_hotel_info(hotel_id: str) -> dict:
    hotel = HOTEL_DATA.get(hotel_id)

    if not hotel:
        return {
            "found": False,
            "hotel_id": hotel_id,
            "hotel_name": None,
        }

    return {
        "found": True,
        "hotel_id": hotel_id,
        "hotel_name": hotel["hotel_name"],
    }


def retrieve_policy(hotel_id: str, query: str) -> dict:
    if hotel_id not in HOTEL_DATA:
        return {
            "found": False,
            "text": None,
            "score": None,
        }

    policies = HOTEL_DATA[hotel_id]["policies"]

    best_score = -1.0
    best_text = None

    for policy_text in policies:
        score = keyword_score(query, policy_text)

        if score > best_score:
            best_score = score
            best_text = policy_text

    print("DEBUG retrieve_policy:", {
        "hotel_id": hotel_id,
        "query": query,
        "best_text": best_text,
        "best_score": best_score,
    })

    if best_text is None or best_score <= 0:
        return {
            "found": False,
            "text": None,
            "score": best_score,
        }

    return {
        "found": True,
        "text": best_text,
        "score": best_score,
    }