from classifier import parse_guest_request

messages = [
    "What time is breakfast?",
    "What time is check out?",
    "Do you have wifi?",
    "Is parking available?",
    "Can I check out 2 hours late?"
]

for msg in messages:
    print("\nGuest message:", msg)
    print(parse_guest_request(msg))