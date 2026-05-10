import re

from app.catalog.models import Assessment

TOKEN_RE = re.compile(r"[a-z0-9+#.]+")


def tokenize(text: str) -> set[str]:
    return set(TOKEN_RE.findall(text.lower()))


def keyword_score(query: str, assessment: Assessment) -> float:
    query_tokens = tokenize(query)
    document_tokens = tokenize(assessment.to_document())
    if not query_tokens or not document_tokens:
        return 0.0
    overlap = query_tokens & document_tokens
    return len(overlap) / max(len(query_tokens), 1)

