import json
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

PROMPT = """Read this internship or scholarship posting. Reply with only JSON, using these keys:
"title", "organization", "type" ("internship" or "scholarship"), "deadline" (YYYY-MM-DD, or null if none is listed),
"location", "required_skills" (a list), "preferred_skills" (a list), "eligibility" (a short summary),"technologies" (a list of specific languages, frameworks and tools mentioned anywhere in the posting, as short names like "Python", "SQL", "AWS", "Git").
Do not guess. If something isn't in the posting, use null or an empty list.

Posting:
"""


def extract_posting(text):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": PROMPT + text}],
    )
    if response.stop_reason == "max_tokens":
        raise ValueError("AI response was cut off. Try raising max_tokens.")
    text = next(block.text for block in response.content if block.type == "text")
    text = text.strip().removeprefix("```json").removeprefix("```").removesuffix("```")
    return json.loads(text)