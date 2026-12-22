from app.retrieval.retriever import AssessmentRetriever


def test_retriever_returns_seed_java_match():
    results = AssessmentRetriever().retrieve("mid level java backend developer", top_k=3)
    names = [item.name.lower() for item in results]
    assert any("java" in name for name in names)

