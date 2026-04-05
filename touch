from hybrid_retriever import retrieve_policy_hybrid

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
    result = retrieve_policy_hybrid(hotel_id, query)

    print("\n==============================")
    print("Query:", query)
    print("Method used:", result["method"])
    print("Found:", result["found"])
    print("Best Text:", result["text"])
    print("Score:", result["score"])