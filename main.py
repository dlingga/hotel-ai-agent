from orchestrator import run_workflow
from session_store import get_session_state, set_hotel
from knowledge_base import get_hotel_info


def try_handle_command(user_message: str) -> bool:
    lower = user_message.lower().strip()

    if lower.startswith("switch hotel to "):
        hotel_id = lower.replace("switch hotel to ", "").strip()

        hotel_info = get_hotel_info(hotel_id)

        if hotel_info["found"]:
            set_hotel(hotel_id)
            print(f"\nSwitched active hotel to {hotel_info['hotel_name']} ({hotel_id}).")
        else:
            print(f"\nHotel '{hotel_id}' was not found in the knowledge base.")

        return True

    if lower == "show session":
        print("\nCurrent session state:")
        print(get_session_state())
        return True

    if lower == "help":
        print("\nAvailable commands:")
        print("- switch hotel to hotel_101")
        print("- switch hotel to hotel_202")
        print("- show session")
        print("- exit")
        return True

    return False


if __name__ == "__main__":
    print("Hotel Agent is running.")
    print("Type a guest message. Type 'exit' to quit.")
    print("Type 'help' for commands.\n")

    while True:
        user_message = input("Guest: ").strip()

        if user_message.lower() == "exit":
            print("Goodbye.")
            break

        if not user_message:
            print("Please enter a message.")
            continue

        if try_handle_command(user_message):
            continue

        result = run_workflow(user_message)

        print("\nParsed request:")
        print(result["parsed_request"])

        print("\nResolved workflow intent:")
        print(result["resolved_workflow_intent"])

        print("\nSession state:")
        print(result["session_state"])

        print("\nFinal guest reply:")
        print(result["reply"])