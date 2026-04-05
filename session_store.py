session_state = {
    "hotel_id": "hotel_101",
    "booking_id": "BK123",
    "guest_name": "Mr. Lingga",
    "last_intent": None,
    "last_requested_hours": None,
    "last_additional_nights": None,
}


def get_session_state() -> dict:
    return session_state


def set_active_request(intent=None, requested_hours=None, additional_nights=None) -> None:
    session_state["last_intent"] = intent
    session_state["last_requested_hours"] = requested_hours
    session_state["last_additional_nights"] = additional_nights


def clear_active_request() -> None:
    session_state["last_intent"] = None
    session_state["last_requested_hours"] = None
    session_state["last_additional_nights"] = None


def set_hotel(hotel_id: str) -> None:
    session_state["hotel_id"] = hotel_id
    clear_active_request()