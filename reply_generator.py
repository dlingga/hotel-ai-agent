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


def generate_guest_reply(user_message: str, tool_context: str) -> str:
    system_prompt = """
You are a helpful hotel assistant.

Your task is to write a short, polite, professional reply to the guest.

Rules:
- Keep the response concise.
- Use the tool context provided.
- Do not invent facts beyond the tool context.
"""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=200,
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": f"""
Guest message:
{user_message}

Tool context:
{tool_context}
"""
            }
        ]
    )

    return response.content[0].text.strip()