import hashlib
import math
import re


TOKEN_RE = re.compile(r"[a-z0-9+#.]+")


class HashEmbeddingFunction:
    """Small deterministic embedding function for local ChromaDB development.

    This keeps the project runnable without downloading an embedding model.
    You can swap this with Gemini/OpenAI/SentenceTransformer embeddings later.
    """

    def __init__(self, dimensions: int = 384):
        self.dimensions = dimensions

    def __call__(self, input: list[str]) -> list[list[float]]:
        return [self._embed(text) for text in input]

    def _embed(self, text: str) -> list[float]:
        vector = [0.0] * self.dimensions
        tokens = TOKEN_RE.findall(text.lower())
        for token in tokens:
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            index = int.from_bytes(digest[:4], "big") % self.dimensions
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[index] += sign

        norm = math.sqrt(sum(value * value for value in vector))
        if norm == 0:
            return vector
        return [value / norm for value in vector]

