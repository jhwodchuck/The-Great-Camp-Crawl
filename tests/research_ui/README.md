# Research UI Tests (`tests/research_ui/`)

This directory contains unit and integration tests for the **Research UI** FastAPI backend (`apps/research-ui/backend`).

---

## Test Coverage

| Test File | Target Modules | Scenarios Tested |
|---|---|---|
| [`test_backend_api.py`](./test_backend_api.py) | `auth.py`, `missions.py`, `contributions.py`, `reviews.py`, `plans.py` | User registration/login, JWT validation, mission creation, child camp submissions, evidence attachment, parent review workflow, and itinerary planning |

---

## Running UI Tests

```bash
python -m pytest tests/research_ui/ -v
```

The test runner initializes an in-memory SQLite database instance to ensure tests run isolated and fast without side effects.
