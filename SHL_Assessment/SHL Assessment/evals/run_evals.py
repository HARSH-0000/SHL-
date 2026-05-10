import json

from app.agent.chat_agent import ChatAgent
from app.schemas import ChatRequest


def main() -> None:
    cases = json.loads(open("evals/test_cases.json", encoding="utf-8").read())
    agent = ChatAgent()
    passed = 0
    for case in cases:
        response = agent.respond(ChatRequest.model_validate({"messages": case["messages"]}))
        has_recommendations = bool(response.recommendations)
        ok = has_recommendations == case["expect_recommendations"]
        passed += int(ok)
        print(f"{'PASS' if ok else 'FAIL'}: {case['name']}")
        print(f"  reply: {response.reply}")
    print(f"{passed}/{len(cases)} evals passed.")


if __name__ == "__main__":
    main()

