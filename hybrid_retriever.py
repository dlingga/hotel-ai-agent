from knowledge_base import retrieve_policy
from knowledge_base_semantic import retrieve_policy_semantic


def retrieve_policy_hybrid(hotel_id: str, query: str, keyword_threshold: float = 0.6) -> dict:
    """
    Hybrid retrieval:
    1. Try keyword retrieval first
    2. If keyword score is strong enough, use it
    3. Otherwise fall back to semantic retrieval
    """

    keyword_result = retrieve_policy(hotel_id, query)

    if keyword_result["found"] and keyword_result["score"] is not None:
        if keyword_result["score"] >= keyword_threshold:
            return {
                "method": "keyword",
                "text": keyword_result["text"],
                "score": keyword_result["score"],
                "found": True,
            }

    semantic_result = retrieve_policy_semantic(hotel_id, query)

    return {
        "method": "semantic",
        "text": semantic_result["text"],
        "score": semantic_result["score"],
        "found": semantic_result["text"] is not None,
    }