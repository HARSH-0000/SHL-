import json
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"
RAW_DIR = Path("data/raw")


def clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def scrape_catalog(url: str = CATALOG_URL) -> list[dict[str, str]]:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    (RAW_DIR / "shl_catalog.html").write_text(response.text, encoding="utf-8")

    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.select("table tbody tr")
    records: list[dict[str, str]] = []

    for row in rows:
        cells = [clean_text(cell.get_text(" ")) for cell in row.select("td")]
        link = row.select_one("a[href]")
        if not cells or not link:
            continue

        name = clean_text(link.get_text(" ")) or cells[0]
        href = urljoin(url, link["href"])
        combined = " ".join(cells).lower()
        if "job solution" in combined and "individual" not in combined:
            continue

        records.append(
            {
                "name": name,
                "url": href,
                "raw_text": " | ".join(cells),
            }
        )

    return records


def main() -> None:
    records = scrape_catalog()
    output = RAW_DIR / "shl_catalog_raw.json"
    output.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Scraped {len(records)} raw catalog records to {output}.")


if __name__ == "__main__":
    main()

