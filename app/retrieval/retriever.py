from app.catalog.loader import load_catalog
from app.catalog.models import Assessment
from app.config import get_settings
from app.db.chroma_client import get_chroma_collection
from app.retrieval.scoring import keyword_score


class AssessmentRetriever:
    def __init__(self):
        self.settings = get_settings()

    def retrieve(self, query: str, top_k: int | None = None) -> list[Assessment]:
        limit = top_k or self.settings.retrieval_top_k
        try:
            return self._retrieve_from_chroma(query, limit)
        except Exception:
            return self._retrieve_from_json(query, limit)

    def _retrieve_from_chroma(self, query: str, top_k: int) -> list[Assessment]:
        collection = get_chroma_collection()
        results = collection.query(query_texts=[query], n_results=top_k)
        metadatas = results.get("metadatas", [[]])[0]
        ids = results.get("ids", [[]])[0]
        documents = results.get("documents", [[]])[0]

        assessments: list[Assessment] = []
        for index, metadata in enumerate(metadatas):
            assessments.append(
                Assessment(
                    id=ids[index],
                    name=metadata["name"],
                    url=metadata["url"],
                    test_type=metadata["test_type"],
                    description=documents[index] if index < len(documents) else "",
                    duration=metadata.get("duration") or None,
                    skills=[
                        item.strip()
                        for item in metadata.get("skills", "").split(",")
                        if item.strip()
                    ],
                    keywords=[
                        item.strip()
                        for item in metadata.get("keywords", "").split(",")
                        if item.strip()
                    ],
                )
            )
        if assessments:
            return assessments
        return self._retrieve_from_json(query, top_k)

    def _retrieve_from_json(self, query: str, top_k: int) -> list[Assessment]:
        catalog = load_catalog()
        ranked = sorted(
            catalog,
            key=lambda assessment: keyword_score(query, assessment),
            reverse=True,
        )
        return [assessment for assessment in ranked[:top_k] if keyword_score(query, assessment) > 0]

