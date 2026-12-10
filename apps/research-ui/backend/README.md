# Research UI Backend (`apps/research-ui/backend/`)

FastAPI REST API powering the **Research UI** collaborative camp research application.

---

## Overview

The backend provides the API services for user authentication, research missions, crowdsourced/family camp contributions, structured evidence gathering, review workflows, and summer camp planning itineraries.

---

## Architecture & File Structure

```text
apps/research-ui/backend/
├── main.py              # FastAPI application initialization & CORS config
├── database.py          # SQLAlchemy engine, session maker, DB URL resolution
├── models.py            # SQLAlchemy ORM models (User, Mission, Contribution, Plan, etc.)
├── schemas.py           # Pydantic request/response validation schemas
├── auth.py              # JWT tokens, password hashing (bcrypt), role dependencies
├── requirements.txt     # Python dependencies (FastAPI, SQLAlchemy, PyJWT, psycopg2, etc.)
├── vercel.json          # Vercel serverless deployment routing config
├── api/
│   └── index.py         # Vercel serverless entry point exporting the FastAPI app
└── routers/
    ├── auth.py          # /api/auth/register, /api/auth/login, /api/auth/me
    ├── missions.py      # /api/missions (CRUD for child research assignments)
    ├── contributions.py # /api/contributions (camp submissions and statuses)
    ├── evidence.py      # /api/evidence (URL clips, notes, snapshots)
    ├── answers.py       # /api/answers (structured Q&A responses per camp)
    ├── reviews.py       # /api/reviews (editorial review queue actions)
    ├── plans.py         # /api/plans (summer camp plan itineraries & items)
    └── export.py        # /api/export (export approved records to JSONL/dossiers)
```

---

## Database Configuration

The application automatically adapts to its runtime environment:

- **Local Development**: Defaults to SQLite at `data/staging/research_ui.db`.
- **Production (Vercel)**: Connects to managed PostgreSQL (e.g., Neon) using `RESEARCH_UI_DATABASE_URL` or `DATABASE_URL`. SQLite is intentionally rejected in production to guarantee persistence across serverless invocations.

---

## Running Locally

1. Set up your Python environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Start the development server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

3. Explore interactive API documentation:
   - Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
   - ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## Running Tests

Run the backend test suite from the repository root:

```bash
python -m pytest tests/research_ui/ -v
```
