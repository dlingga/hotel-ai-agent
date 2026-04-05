from classifier import parse_guest_request

test_messages = [
    "Can I check out 2 hours late?",
    "Can I check out 3 hours later?",
    "Do you have a better room available?",
    "Can I stay one more night?",
    "I want to extend my stay by 2 nights.",
    "What time is breakfast?"
]

for msg in test_messages:
    print("\nGuest message:", msg)
    result = parse_guest_request(msg)
    print(result)