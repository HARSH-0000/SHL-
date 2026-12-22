from pydantic import BaseModel, Field


class Assessment(BaseModel):
    id: str
    name: str
    url: str
    test_type: str
    description: str = ""
    duration: str | None = None
    skills: list[str] = Field(default_factory=list)
    keywords: list[str] = Field(default_factory=list)

    def to_document(self) -> str:
        parts = [
            self.name,
            self.test_type,
            self.description,
            self.duration or "",
            " ".join(self.skills),
            " ".join(self.keywords),
        ]
        return ". ".join(part for part in parts if part).strip()

    def to_metadata(self) -> dict[str, str]:
        return {
            "name": self.name,
            "url": self.url,
            "test_type": self.test_type,
            "duration": self.duration or "",
            "skills": ", ".join(self.skills),
            "keywords": ", ".join(self.keywords),
        }

