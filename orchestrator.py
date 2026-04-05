from classifier import parse_guest_request
from tools import (
    check_late_checkout_availability,
    calculate_late_checkout_fee,
    check_stay_extension_availability,
    get_breakfast_offer,
    get_upgrade_options,
)
from knowledge_base import get_hotel_info, retrieve_policy
from reply_generator import generate_guest_reply
from session_store import get_session_state, set_active_request, clear_active_request


def run_workflow(user_message: str) -> dict:
    session = get_session_state()
    hotel_id = session["hotel_id"]

    parsed_request = parse_guest_request(user_message)
    parsed_intent = parsed_request["intent"]

    requested_hours = parsed_request["requested_hours"]
    additional_nights = parsed_request["additional_nights"]
    # policy_topic = parsed_request["policy_topic"]

    resolved_workflow_intent = parsed_intent

    if parsed_intent == "confirmation":
        if session["last_intent"] == "late_checkout" and session["last_requested_hours"]:
            resolved_workflow_intent = "late_checkout_confirmation"
        elif session["last_intent"] == "stay_extension" and session["last_additional_nights"]:
            resolved_workflow_intent = "stay_extension_confirmation"

    elif parsed_intent == "rejection":
        if session["last_intent"] in ["late_checkout", "stay_extension", "room_upgrade"]:
            resolved_workflow_intent = "request_rejection"

    hotel_info = get_hotel_info(hotel_id)
    hotel_name = hotel_info["hotel_name"] if hotel_info["found"] else "the hotel"

    if resolved_workflow_intent == "late_checkout":
        booking_id = session["booking_id"]
        requested_hours = requested_hours or 1

        availability = check_late_checkout_availability(booking_id)

        if not availability["available"]:
            tool_context = f"Late checkout is not available at {hotel_name}."
        elif requested_hours > availability["max_extra_hours"]:
            tool_context = f"""
Late checkout at {hotel_name} is only available for up to {availability['max_extra_hours']} hours.
The guest requested {requested_hours} hours, which exceeds the allowed limit.
"""
        else:
            pricing = calculate_late_checkout_fee(requested_hours)

            tool_context = f"""
Hotel name: {hotel_name}.
Late checkout is available.
Guest name: {session['guest_name']}.
Booking ID: {booking_id}.
Maximum extra hours allowed: {availability['max_extra_hours']}.
Requested hours: {requested_hours}.
Fee per hour: ${pricing['fee_per_hour']}.
Total fee: ${pricing['total_fee']}.
Ask the guest whether they would like to proceed.
"""

            set_active_request(
                intent="late_checkout",
                requested_hours=requested_hours,
                additional_nights=None,
            )

        reply = generate_guest_reply(user_message, tool_context)
        
    elif resolved_workflow_intent == "late_checkout_confirmation":
        requested_hours = session["last_requested_hours"]

        tool_context = f"""Hotel name: {hotel_name}.
Guest name: {session['guest_name']}.
Booking ID: {session['booking_id']}.
The guest confirmed a {requested_hours}-hour late checkout.
Acknowledge the confirmation clearly and professionally.
Then proactively suggest:
- breakfast for the next morning
- a room upgrade for additional comfort
Keep it natural, concise, and service-oriented."""


        reply = generate_guest_reply(user_message, tool_context)
        clear_active_request()

    elif resolved_workflow_intent == "stay_extension":
        booking_id = session["booking_id"]
        additional_nights = additional_nights or 1

        extension = check_stay_extension_availability(booking_id, additional_nights)

        if extension["available"]:
            tool_context = f"""
Hotel name: {hotel_name}.
Stay extension is available.
Guest name: {session['guest_name']}.
Booking ID: {booking_id}.
Additional nights requested: {extension['additional_nights']}.
Room type: {extension['room_type']}.
Ask the guest whether they would like to proceed, and mention that final rates will be confirmed by the hotel team.
"""

            set_active_request(
                intent="stay_extension",
                requested_hours=None,
                additional_nights=additional_nights,
            )
        else:
            tool_context = f"Stay extension is not available at {hotel_name} for the requested dates."

        reply = generate_guest_reply(user_message, tool_context)

    elif resolved_workflow_intent == "stay_extension_confirmation":
        additional_nights = session["last_additional_nights"]

        tool_context = f"""
Hotel name: {hotel_name}.
The guest confirmed the stay extension request.
Guest name: {session['guest_name']}.
Booking ID: {session['booking_id']}.
Confirmed additional nights: {additional_nights}.
Please acknowledge the confirmation and say the reservations team will finalize the extension details.
"""

        reply = generate_guest_reply(user_message, tool_context)
        clear_active_request()

    elif resolved_workflow_intent == "request_rejection":
        tool_context = f"""
Hotel name: {hotel_name}.
The guest declined the previously discussed request.
Guest name: {session['guest_name']}.
Booking ID: {session['booking_id']}.
Acknowledge politely and confirm that no further action will be taken unless they need anything else.
"""

        reply = generate_guest_reply(user_message, tool_context)
        clear_active_request()

    elif resolved_workflow_intent == "room_upgrade":
        tool_context = f"""
Hotel name: {hotel_name}.
Room upgrade intent detected.
Guest name: {session['guest_name']}.
Booking ID: {session['booking_id']}.
No upgrade inventory tool is connected yet.
Politely inform the guest that availability needs to be checked by the hotel team.
"""

        set_active_request(
            intent="room_upgrade",
            requested_hours=None,
            additional_nights=None,
        )

        reply = generate_guest_reply(user_message, tool_context)

    # -------- GENERAL QUESTION (RAG RETRIEVAL) --------
    elif resolved_workflow_intent == "general_question":
        print("DEBUG: entered general_question retrieval branch")
        from hybrid_retriever import retrieve_policy_hybrid
        retrieval = retrieve_policy_hybrid(hotel_id, user_message)

        if retrieval["found"]:
            tool_context = f"""Hotel name: {hotel_name}.
Guest name: {session['guest_name']}.
Retrieval method: {retrieval.get('method')}.
Relevant policy information:
{retrieval['text']}
Please answer the guest clearly using this information."""

        else:
            tool_context = f"""
Hotel name: {hotel_name}.
Guest name: {session['guest_name']}.
No relevant policy information was found.
Please respond politely and say the hotel team will confirm.
"""

        reply = generate_guest_reply(user_message, tool_context)

    else:
        tool_context = f"""
Hotel name: {hotel_name}.
Guest name: {session['guest_name']}.
This is a general hotel inquiry.
Answer politely as a helpful hotel assistant.
If the question requires hotel-specific policy or data, state that the hotel team will confirm.
"""

        reply = generate_guest_reply(user_message, tool_context)

    return {
        "parsed_request": parsed_request,
        "resolved_workflow_intent": resolved_workflow_intent,
        "reply": reply,
        "session_state": session,
    }