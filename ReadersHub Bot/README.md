# ReadersHub AI

Provider-agnostic RAG chatbot for ReadersHub.

## Shape

- `frontend/` React chat widget
- `backend/` FastAPI API, RAG pipeline, RSS ingestion, provider layer
- `data/` local article/cache data
- `chroma/` local ChromaDB persistence
- `scripts/` helper commands

## First Config Values Needed

Use the root `.env` file and set:

- `READERSHUB_RSS_URL`
- `LLM_PROVIDER`
- `OLLAMA_MODEL`
- `GEMINI_API_KEY` when using Gemini
