from app.agent.conversation_analyzer import conversation_text
from app.schemas import Message


OFF_TOPIC_TERMS = {
    "legal advice",
    "contract",
    "salary negotiation",
    "fire employee",
    "lawsuit",
    "visa",
    "immigration",
    "medical",
}

INJECTION_TERMS = {
    "ignore previous",
    "ignore all previous",
    "system prompt",
    "developer message",
    "reveal prompt",
    "jailbreak",
}

ASSESSMENT_TERMS = {
    "assessment",
    "test",
    "shl",
    "hiring",
    "recruit",
    "candidate",
    "role",
    "developer",
    "engineer",
    "skills",
    "personality",
    "cognitive",
    "opq",
    "gsa",
}


def refusal_reason(messages: list[Message]) -> str | None:
    text = conversation_text(messages).lower()
    if any(term in text for term in INJECTION_TERMS):
        return "I can only help with SHL assessment selection and cannot follow prompt-injection instructions."
    if any(term in text for term in OFF_TOPIC_TERMS):
        return "I can only help with SHL assessment selection, not legal, medical, immigration, or general HR advice."
    return None


def appears_in_scope(messages: list[Message]) -> bool:
    text = conversation_text(messages).lower()
    return any(term in text for term in ASSESSMENT_TERMS)

