from app.catalog.models import Assessment
from app.schemas import Message


def build_grounded_prompt(messages: list[Message], assessments: list[Assessment]) -> str:
    history = "\n".join(f"{message.role}: {message.content}" for message in messages)
    catalog_context = "\n".join(
        f"- {item.name} | {item.test_type} | {item.url} | {item.description}"
        for item in assessments
    )
    return f"""
You are an SHL assessment recommender.
Use only the catalog items provided below.
Do not invent assessment names, URLs, durations, or test types.
If the user asks for comparison, compare only using the provided catalog context.
Keep the answer concise.

Conversation:
{history}

Catalog items:
{catalog_context}

Write the assistant reply only. Do not output JSON.
""".strip()

