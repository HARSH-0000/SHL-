import json
from pathlib import Path

from app.catalog.models import Assessment
from app.config import get_settings


def load_catalog(path: Path | None = None) -> list[Assessment]:
    settings = get_settings()
    catalog_path = path or settings.catalog_path
    if not catalog_path.exists():
        return []

    with catalog_path.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    return [Assessment.model_validate(item) for item in payload]

