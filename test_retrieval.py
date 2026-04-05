from knowledge_base import retrieve_policy

test_cases = [
    ("hotel_101", "what is the breakfast time?"),
    ("hotel_101", "when can i eat in the morning?"),
    ("hotel_101", "what time is check out?"),
    ("hotel_101", "is wifi free?"),
    ("hotel_101", "how much is parking?"),
    ("hotel_101", "where do i leave my car?"),
    ("hotel_202", "what is the breakfast time?"),
    ("hotel_202", "is parking available?"),
]

for hotel_id, query in test_cases:
    result = retrieve_policy(hotel_id, query)

    print("\n---")
    print("Hotel ID:", hotel_id)
    print("Query:", query)
    print("Found:", result["found"])
    print("Best Text:", result["text"])
    print("Score:", result["score"])