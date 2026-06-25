# agent-scaffold

Scaffold for an agentic chat app: a FastAPI backend running a LangChain
tool-calling agent (OpenAI), with chat history persisted in SQLite, and a
Next.js/TypeScript frontend.

## Stack

- Backend: FastAPI, Pydantic, LangChain (`langchain.agents.create_agent`,
  langgraph under the hood), OpenAI via `langchain-openai`, SQLite
  (via `langgraph-checkpoint-sqlite` for agent/thread state).
- Frontend: Next.js 16 (App Router), TypeScript, Tailwind CSS.
- Package management: `uv` (backend), `npm` (frontend).

## Layout

```
backend/
  app/
    main.py      # FastAPI app, CORS, route registration
    config.py     # pydantic-settings, reads .env
    agent.py      # builds the LangChain agent, sqlite-backed thread memory
    tools.py      # agent tools
    db.py         # sqlite connection + langgraph SqliteSaver checkpointer
    models.py     # pydantic request/response models
    routes/
      chat.py      # POST /api/chat, GET /api/chat/{session_id}/history
  chat_history.db  # sqlite db (gitignored, created on first run)
frontend/
  app/
    page.tsx      # chat UI (client component)
```

## Commands

Backend (run from `backend/`):
- `uv sync` — install dependencies
- `uv run uvicorn app.main:app --reload` — run dev server (http://localhost:8000)
- `uv run pytest` — run tests
- `uv run ruff check .` — lint (add `--fix` to autofix)
- `uv add <package>` — add a dependency

Frontend (run from `frontend/`):
- `npm install`
- `npm run dev` — run dev server (http://localhost:3000)
- `npm run build`

## Environment variables

- `backend/.env` (copy from `backend/.env.example`): `OPENAI_API_KEY`,
  `OPENAI_MODEL`, `DATABASE_URL`, `CORS_ORIGINS`.
- `frontend/.env.local` (copy from `frontend/.env.example`):
  `NEXT_PUBLIC_API_URL`.

## Notes

- Agent thread/session memory is keyed by `session_id` (sent from the
  frontend, persisted in `localStorage`) and stored via langgraph's
  `SqliteSaver` checkpointer in `backend/chat_history.db`.
- To add a new agent tool, add a `@tool`-decorated function to
  `backend/app/tools.py` and include it in `TOOLS`.
- `frontend/AGENTS.md` flags that this Next.js version may differ from
  training data on routing/caching APIs — check `node_modules/next/dist/docs/`
  before relying on prior knowledge of Next.js conventions.
