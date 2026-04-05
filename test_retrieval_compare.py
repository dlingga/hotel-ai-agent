from knowledge_base import retrieve_policy
from knowledge_base_embeddings import retrieve_policy_embedding

test_cases = [
    ("hotel_101", "what is the breakfast time?"),
    ("hotel_101", "when can i eat in the morning?"),
    ("hotel_101", "what time is check out?"),
    ("hotel_101", "is wifi free?"),
    ("hotel_101", "how much is parking?"),
    ("hotel_101", "where do i leave my car?"),
    ("hotel_101", "is internet included?"),
    ("hotel_202", "what is the breakfast time?"),
    ("hotel_202", "is parking available?"),
]

for hotel_id, query in test_cases:
    keyword_result = retrieve_policy(hotel_id, query)
    embedding_result = retrieve_policy_embedding(hotel_id, query)

    print("\n==============================")
    print("Hotel ID:", hotel_id)
    print("Query:", query)

    print("\nKeyword Retrieval:")
    print("Found:", keyword_result["found"])
    print("Best Text:", keyword_result["text"])
    print("Score:", keyword_result["score"])

    print("\nEmbedding Retrieval:")
    print("Found:", embedding_result["found"])
    print("Best Text:", embedding_result["text"])
    print("Score:", embedding_result["score"])