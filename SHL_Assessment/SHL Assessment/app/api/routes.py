from fastapi import APIRouter

from app.agent.chat_agent import ChatAgent
from app.schemas import ChatRequest, ChatResponse

router = APIRouter()
agent = ChatAgent()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    return agent.respond(request)

