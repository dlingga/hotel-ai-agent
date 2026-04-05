import os
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("ANTHROPIC_API_KEY")

if not api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in .env file")

client = Anthropic(api_key=api_key)


def parse_guest_request(user_message: str) -> dict:
    """
    Parse the guest request into structured fields.
    """

    system_prompt = """
You are a hotel request parser.

Analyze the guest message and return the exact format below:

INTENT: <one of: late_checkout, room_upgrade, stay_extension, breakfast_addon, upgrade_interest, confirmation, rejection, general_question>
NEEDS_AVAILABILITY_CHECK: <yes or no>
REQUESTED_HOURS: <integer or none>
ADDITIONAL_NIGHTS: <integer or none>

Rules:
- Return only the four lines above.
- Do not include explanations.
- If the guest asks to check out later, classify as late_checkout.
- If the guest asks for a better room, classify as room_upgrade.
- If the guest asks to stay longer, extend the booking, or add another night, classify as stay_extension.
- If the guest says things like "yes", "ok", "okay", "please proceed", "go ahead", classify as confirmation.
- If the guest says things like "no thanks", "cancel", "never mind", classify as rejection.
- If no hour count is clearly stated, REQUESTED_HOURS should be none.
- If no additional night count is clearly stated, ADDITIONAL_NIGHTS should be none.
- If the guest says "one more night", ADDITIONAL_NIGHTS should be 1.
"""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=150,
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    raw_text = response.content[0].text.strip()

    result = {
        "intent": None,
        "needs_availability_check": None,
        "requested_hours": None,
        "additional_nights": None,
        "raw_output": raw_text
    }

    for line in raw_text.splitlines():
        if line.startswith("INTENT:"):
            result["intent"] = line.replace("INTENT:", "").strip()

        elif line.startswith("NEEDS_AVAILABILITY_CHECK:"):
            value = line.replace("NEEDS_AVAILABILITY_CHECK:", "").strip().lower()
            result["needs_availability_check"] = (value == "yes")

        elif line.startswith("REQUESTED_HOURS:"):
            value = line.replace("REQUESTED_HOURS:", "").strip().lower()
            result["requested_hours"] = None if value == "none" else int(value)

        elif line.startswith("ADDITIONAL_NIGHTS:"):
            value = line.replace("ADDITIONAL_NIGHTS:", "").strip().lower()
            result["additional_nights"] = None if value == "none" else int(value)

    return result