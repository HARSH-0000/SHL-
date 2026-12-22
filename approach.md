# Approach

## Design

The system is a stateless FastAPI service. Every `POST /chat` request carries the full conversation history, so the API does not store session state. The chat agent runs a simple decision pipeline: scope guard, clarification check, retrieval, grounded reply generation, and strict response formatting.

## Retrieval

The catalog is stored in ChromaDB. Each assessment is converted into a searchable document containing name, test type, description, duration, skills, and keywords. Metadata stores the exact name, URL, and test type returned by the API. Version 1 uses a deterministic local hash embedding function so the project can run without downloading external embedding models. This can later be replaced with Gemini embeddings or another embedding provider.

## Prompting

Gemini receives only the conversation history and retrieved catalog items. The prompt instructs it not to invent assessment names, URLs, durations, or test types. The API response itself is assembled by Python from retrieved metadata, which keeps the schema reliable even if the model output varies.

## Evaluation

The first evaluation set checks three behaviors: vague requests trigger clarification, role-specific requests return recommendations, and off-topic requests are refused. The next step is to add public conversation traces and compute Recall@10 against expected shortlists.

## What To Improve Next

- Replace the seed catalog with fully scraped SHL Individual Test Solutions.
- Add stronger extraction for duration, remote testing, adaptive support, and test families.
- Add hybrid retrieval: keyword scoring plus Chroma vector similarity.
- Add trace-based Recall@10 evaluation.
