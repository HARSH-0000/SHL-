from functools import lru_cache
from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
CATALOG_PATH = DATA_DIR / "processed" / "shl_catalog.json"
CHROMA_PATH = ROOT_DIR / "chroma_db"


class Settings(BaseSettings):
    gemini_api_key: str | None = Field(default=None, alias="GEMINI_API_KEY")
    gemini_model: str = Field(default="gemini-1.5-flash", alias="GEMINI_MODEL")
    catalog_path: Path = Field(default=CATALOG_PATH, alias="CATALOG_PATH")
    chroma_path: Path = Field(default=CHROMA_PATH, alias="CHROMA_PATH")
    chroma_collection: str = Field(default="shl_assessments", alias="CHROMA_COLLECTION")
    retrieval_top_k: int = Field(default=10, alias="RETRIEVAL_TOP_K")

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()

