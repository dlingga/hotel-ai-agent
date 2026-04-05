from knowledge_base import retrieve_policy
from knowledge_base_semantic import retrieve_policy_semantic

test_cases = [
    ("hotel_101", "what is the breakfast time?"),
    ("hotel_101", "when can i eat in the morning?"),
    ("hotel_101", "what time is check out?"),
    ("hotel_101", "is wifi free?"),
    ("hotel_101", "how much is parking?"),
    ("hotel_101", "where do i leave my car?"),
    ("hotel_101", "is internet included?"),
]

for hotel_id, query in test_cases:
    keyword_result = retrieve_policy(hotel_id, query)
    semantic_result = retrieve_policy_semantic(hotel_id, query)

    print("\n==============================")
    print("Query:", query)

    print("\nKeyword Retrieval:")
    print("Best Text:", keyword_result["text"])
    print("Score:", keyword_result["score"])

    print("\nSemantic Retrieval (Claude):")
    print("Best Text:", semantic_result["text"])
    print("Score:", semantic_result["score"])