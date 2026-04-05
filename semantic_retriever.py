from anthropic import Anthropic
import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def score_similarity(query: str, text: str) -> float:
    prompt = f"""
You are a semantic similarity evaluator.

Score how relevant the following policy text is to the user query.

Query:
{query}

Policy:
{text}

Return ONLY a number between 0 and 1.
"""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=10,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()

    try:
        return float(raw)
    except:
        return 0.0