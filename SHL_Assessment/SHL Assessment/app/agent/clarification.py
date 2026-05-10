from app.agent.conversation_analyzer import conversation_text
from app.schemas import Message


def clarification_question(messages: list[Message]) -> str:
    text = conversation_text(messages).lower()
    if not any(term in text for term in ["developer", "engineer", "sales", "manager", "analyst", "support", "graduate"]):
        return "What role are you hiring for, and what skills should the assessment measure?"
    if not any(term in text for term in ["junior", "mid", "senior", "entry", "graduate", "year"]):
        return "What seniority or experience level is this role targeting?"
    return "Which capabilities matter most: technical skills, cognitive ability, personality, communication, or leadership?"

