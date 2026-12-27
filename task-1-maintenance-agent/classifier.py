import json
import os
from groq import Groq
from models import ComplaintAnalysis
from prompt import SYSTEM_PROMPT, build_user_prompt


def classify_complaint(complaint: str) -> ComplaintAnalysis:
    cleaned = complaint.strip()
    if not cleaned:
        raise ValueError("Complaint cannot be empty.")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Set it in your .env file.")

    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        temperature=0,
        reasoning_effort="low",
        max_completion_tokens=1024,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(cleaned)},
        ],
    )

    raw_content = response.choices[0].message.content
    if not raw_content:
        raise RuntimeError("LLM returned an empty response.")

    parsed = json.loads(raw_content)

    category = str(parsed.get("category", "Unknown")).strip().title()
    priority = str(parsed.get("priority", "Medium")).strip().title()
    reason = str(parsed.get("reason", "Classified via LLM")).strip()

    return ComplaintAnalysis(
        complaint=cleaned,
        category=category,
        priority=priority,
        reason=reason,
    )