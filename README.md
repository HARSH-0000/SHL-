# Conversational Assessment Recommender

A FastAPI + ChromaDB + Gemini project that recommends SHL assessments from a catalog-grounded chat workflow.

## What It Does

- Accepts stateless conversation history through `POST /chat`
- Clarifies vague requests before recommending
- Retrieves catalog items from ChromaDB
- Uses Gemini for grounded natural-language replies when `GEMINI_API_KEY` is configured
- Refuses off-topic or prompt-injection style requests
- Returns a strict evaluator-friendly JSON schema

`test_type` uses compact catalog-style codes in API responses: `K` for knowledge/skills, `A` for ability, `P` for personality, `S` for situational judgment, `M` for motivation, `J` for job-focused, and `O` for other.

## Setup

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Add your Gemini API key to `.env`.

## Build The ChromaDB Index

The repo includes a small seed catalog so the app can run immediately.

```bash
py scripts/build_chroma_index.py
```

To scrape and rebuild from the live SHL catalog:

```bash
py scraper/scrape_shl.py
py scraper/clean_catalog.py
py scripts/build_chroma_index.py
```

## Run API

```bash
uvicorn app.main:app --reload
```

Health check:

```bash
curl http://localhost:8000/health
```

Chat request:

```bash
curl -X POST http://localhost:8000/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"messages\":[{\"role\":\"user\",\"content\":\"I am hiring a mid-level Java developer with stakeholder communication needs.\"}]}"
```

## Run Streamlit UI

```bash
streamlit run ui/streamlit_app.py
```

## Run Evals

```bash
py evals/run_evals.py
pytest
```
