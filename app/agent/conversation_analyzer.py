from app.schemas import Message


ROLE_TERMS = {
    "developer",
    "engineer",
    "sales",
    "manager",
    "analyst",
    "support",
    "graduate",
    "java",
    "python",
    "frontend",
    "backend",
    "fullstack",
}

SKILL_TERMS = {
    "coding",
    "communication",
    "personality",
    "cognitive",
    "reasoning",
    "leadership",
    "stakeholder",
    "language",
    "aptitude",
    "technical",
}


def conversation_text(messages: list[Message]) -> str:
    return "\n".join(f"{message.role}: {message.content}" for message in messages)


def latest_user_message(messages: list[Message]) -> str:
    for message in reversed(messages):
        if message.role == "user":
            return message.content
    return ""


def has_enough_context(messages: list[Message]) -> bool:
    text = conversation_text(messages).lower()
    has_role = any(term in text for term in ROLE_TERMS)
    has_skill = any(term in text for term in SKILL_TERMS)
    has_experience = any(term in text for term in ["year", "entry", "junior", "mid", "senior"])
    return has_role and (has_skill or has_experience)


def build_retrieval_query(messages: list[Message]) -> str:
    user_parts = [message.content for message in messages if message.role == "user"]
    return " ".join(user_parts)[-2000:]

