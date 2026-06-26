# agent-scaffold

A scaffold for an agentic chat app: a FastAPI backend running a LangChain
tool-calling agent (OpenAI), with chat history persisted in SQLite, and a
Next.js/TypeScript frontend with streaming responses.

## Stack

- **Backend**: FastAPI, Pydantic, LangChain (`langchain.agents.create_agent`,
  LangGraph under the hood), OpenAI via `langchain-openai`, SQLite for
  agent/thread memory (`langgraph-checkpoint-sqlite`).
- **Frontend**: Next.js 16 (App Router), TypeScript, Tailwind CSS,
  `react-markdown` for rendering assistant responses.
- **Package management**: `uv` (backend), `npm` (frontend).

## Getting started

### Backend

```bash
cd backend
cp .env.example .env   # then fill in OPENAI_API_KEY
uv sync
uv run uvicorn app.main:app --reload
```

Runs on http://localhost:8000.

### Frontend

```bash
cd frontend
cp .env.example .env.local
npm install
npm run dev
```

Runs on http://localhost:3000.

## Project layout

```
backend/
  app/
    main.py      # FastAPI app, CORS, route registration
    config.py    # pydantic-settings, reads .env
    agent.py     # builds the LangChain agent, sqlite-backed thread memory
    tools.py     # agent tools
    db.py        # sqlite connection + langgraph SqliteSaver checkpointer
    models.py    # pydantic request/response models
    routes/
      chat.py    # POST /api/chat, POST /api/chat/stream, GET /api/chat/{session_id}/history
  tests/         # pytest
frontend/
  app/
    page.tsx     # chat UI (client component)
    stream.ts    # SSE client for the streaming chat endpoint
    types.ts     # shared request/response types
```

## Testing & linting

```bash
cd backend
uv run pytest
uv run ruff check .   # add --fix to autofix
```

## More detail

See [CLAUDE.md](./CLAUDE.md) for a fuller reference (environment
variables, how to add a new agent tool, etc).
