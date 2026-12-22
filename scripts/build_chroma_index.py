from app.catalog.loader import load_catalog
from app.db.chroma_client import get_chroma_collection


def main() -> None:
    catalog = load_catalog()
    if not catalog:
        raise SystemExit("No catalog records found. Check data/processed/shl_catalog.json.")

    collection = get_chroma_collection()
    collection.upsert(
        ids=[item.id for item in catalog],
        documents=[item.to_document() for item in catalog],
        metadatas=[item.to_metadata() for item in catalog],
    )
    print(f"Indexed {len(catalog)} assessments into ChromaDB.")


if __name__ == "__main__":
    main()

