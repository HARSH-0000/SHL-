from app.agent.clarification import clarification_question
from app.agent.conversation_analyzer import (
    build_retrieval_query,
    has_enough_context,
    latest_user_message,
)
from app.agent.prompt_builder import build_grounded_prompt
from app.agent.scope_guard import appears_in_scope, refusal_reason
from app.catalog.models import Assessment
from app.llm.gemini_client import GeminiClient
from app.retrieval.retriever import AssessmentRetriever
from app.schemas import ChatRequest, ChatResponse, Recommendation


class ChatAgent:
    def __init__(self):
        self.retriever = AssessmentRetriever()
        self.llm = GeminiClient()

    def respond(self, request: ChatRequest) -> ChatResponse:
        refusal = refusal_reason(request.messages)
        if refusal:
            return ChatResponse(reply=refusal, recommendations=[], end_of_conversation=False)

        if not appears_in_scope(request.messages):
            return ChatResponse(
                reply="I can help with SHL assessment recommendations. Tell me the role and skills you want to assess.",
                recommendations=[],
                end_of_conversation=False,
            )

        if self._is_comparison(request):
            return self._compare(request)

        if not has_enough_context(request.messages):
            return ChatResponse(
                reply=clarification_question(request.messages),
                recommendations=[],
                end_of_conversation=False,
            )

        query = build_retrieval_query(request.messages)
        assessments = self.retriever.retrieve(query, top_k=10)
        if not assessments:
            return ChatResponse(
                reply="I could not find a strong catalog match yet. Can you share the role, seniority, and key skills to assess?",
                recommendations=[],
                end_of_conversation=False,
            )

        reply = self._generate_reply(request, assessments)
        return ChatResponse(
            reply=reply,
            recommendations=[
                Recommendation(name=item.name, url=item.url, test_type=item.test_type)
                for item in assessments[:10]
            ],
            end_of_conversation=False,
        )

    def _is_comparison(self, request: ChatRequest) -> bool:
        latest = latest_user_message(request.messages).lower()
        return any(term in latest for term in ["compare", "difference", "versus", " vs "])

    def _compare(self, request: ChatRequest) -> ChatResponse:
        query = latest_user_message(request.messages)
        assessments = self.retriever.retrieve(query, top_k=5)
        if not assessments:
            return ChatResponse(
                reply="I can compare SHL assessments, but I need the assessment names as they appear in the catalog.",
                recommendations=[],
                end_of_conversation=False,
            )

        reply = self._generate_reply(request, assessments)
        return ChatResponse(reply=reply, recommendations=[], end_of_conversation=False)

    def _generate_reply(self, request: ChatRequest, assessments: list[Assessment]) -> str:
        prompt = build_grounded_prompt(request.messages, assessments)
        generated = self.llm.generate(prompt)
        if generated:
            return generated.strip()

        names = ", ".join(item.name for item in assessments[:5])
        return f"Based on the role details, these SHL catalog assessments are the strongest matches: {names}."
