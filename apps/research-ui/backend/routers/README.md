# Backend API Routers (`apps/research-ui/backend/routers/`)

This directory contains the modular route handlers for the **Research UI** FastAPI application.

---

## Router Modules & Endpoints

| Module | Base Path | Key Endpoints | Auth & Permissions | Description |
|---|---|---|---|---|
| `auth.py` | `/api/auth` | `POST /register`, `POST /login`, `GET /me`, `GET /register-options` | Public & Authenticated | User registration, JWT bearer token generation, password hashing, and user profile retrieval |
| `camps.py` | `/api/camps` | `GET /`, `GET /stats`, `GET /{record_id}`, `GET /{record_id}/plans` | Optional Auth | Camp catalog exploration, multi-faceted filtering, statistics aggregation, and plan cross-referencing |
| `missions.py` | `/api/missions` | `GET /`, `POST /`, `GET /{mission_id}`, `PATCH /{mission_id}` | Authenticated (`parent` to create) | Research tasks assigned by parents to children to guide focused discovery |
| `contributions.py` | `/api/contributions` | `GET /`, `POST /`, `GET /{contribution_id}`, `PATCH /{contribution_id}` | Authenticated | Camp candidate submissions created by children or parents |
| `evidence.py` | `/api/evidence` | `GET /`, `POST /`, `DELETE /{evidence_id}` | Authenticated | Attachment of source URLs, quotes, and text evidence snippets to camp contributions |
| `answers.py` | `/api/answers` | `GET /questions`, `GET /`, `PUT /` | Authenticated | Structured Q&A responses per camp (e.g., lodging details, supervision ratios) |
| `reviews.py` | `/api/reviews` | `GET /queue`, `POST /{contribution_id}`, `GET /{contribution_id}` | `parent` role required | Editorial review queue for parents to approve, reject, or request changes on child contributions |
| `plans.py` | `/api/plans` | `GET /`, `POST /`, `GET /{plan_id}`, `PATCH /{plan_id}`, `DELETE /{plan_id}` | Authenticated | Summer camp vacation and schedule planning itineraries with per-camp entries and notes |
| `favorites.py` | `/api/favorites` | `GET /`, `POST /`, `PATCH /{camp_id}`, `DELETE /{camp_id}` | Authenticated | User-specific bookmarking, rating, and priority tagging for camps |
| `export.py` | `/api/export` | `POST /{contribution_id}`, `GET /preview/{contribution_id}` | `parent` role required | Exports approved camp contributions into canonical Markdown dossiers or staging JSONL |
| `scrape.py` | `/api/scrape` | Helper utility endpoints | Authenticated | On-demand web page fetching and title/snippet extraction for quick evidence preview |

---

## Authentication & Role Verification

Routers utilize dependency injection from `auth.py`:

- `get_current_user`: Validates the JWT Bearer token and returns the current `User` ORM record.
- `require_parent`: Ensures the requesting user has the `parent` role.
- `get_optional_user`: Allows public access while decorating the request with user context if authenticated.
