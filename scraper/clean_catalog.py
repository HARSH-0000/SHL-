import hashlib
import json
import re
from pathlib import Path

RAW_PATH = Path("data/raw/shl_catalog_raw.json")
PROCESSED_PATH = Path("data/processed/shl_catalog.json")


def slugify(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if cleaned:
        return cleaned
    return hashlib.sha1(value.encode("utf-8")).hexdigest()[:12]


def infer_test_type(raw_text: str) -> str:
    text = raw_text.lower()
    if any(term in text for term in ["knowledge", "skill", "coding", "java", "python"]):
        return "K"
    if "personality" in text or "opq" in text:
        return "P"
    if any(term in text for term in ["cognitive", "reasoning", "numerical", "deductive"]):
        return "A"
    if "situational" in text or "judgment" in text:
        return "S"
    return "O"


def extract_keywords(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9+#.]+", text.lower())
    stopwords = {"and", "the", "for", "with", "from", "assessment", "test", "solution"}
    keywords: list[str] = []
    for token in tokens:
        if len(token) < 3 or token in stopwords or token in keywords:
            continue
        keywords.append(token)
    return keywords[:20]


def clean_records(raw_records: list[dict[str, str]]) -> list[dict[str, object]]:
    cleaned = []
    seen_urls: set[str] = set()
    for record in raw_records:
        if record["url"] in seen_urls:
            continue
        seen_urls.add(record["url"])
        raw_text = record.get("raw_text", "")
        cleaned.append(
            {
                "id": slugify(record["name"]),
                "name": record["name"],
                "url": record["url"],
                "test_type": infer_test_type(raw_text),
                "description": raw_text,
                "duration": None,
                "skills": [],
                "keywords": extract_keywords(f"{record['name']} {raw_text}"),
            }
        )
    return cleaned


def main() -> None:
    if not RAW_PATH.exists():
        raise SystemExit("Run `python scraper/scrape_shl.py` first.")
    raw_records = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    cleaned = clean_records(raw_records)
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    PROCESSED_PATH.write_text(
        json.dumps(cleaned, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Wrote {len(cleaned)} cleaned records to {PROCESSED_PATH}.")


if __name__ == "__main__":
    main()
