# Applications (`apps/`)

This directory contains applications and user interfaces that accompany **The Great Camp Crawl** data and research pipeline.

---

## Directory Structure

```text
apps/
└── research-ui/          # Child & parent camp research collaboration app
    ├── backend/          # FastAPI REST API + SQLAlchemy ORM
    └── frontend/         # Next.js 16 + React + Tailwind CSS
```

---

## Applications Overview

### [Research UI (`apps/research-ui/`)](./research-ui/README.md)
The **Research UI** is a collaborative platform designed for families to discover, review, curate, and track overnight summer camps together. It gamifies camp research through targeted missions, parent/child workflows, structured evidence capture, and personal itinerary planning.

- **[Frontend (`apps/research-ui/frontend/`)](./research-ui/frontend/README.md)**:
  - Built with **Next.js 16 (App Router)**, **React 19**, and **Tailwind CSS**.
  - Interactive camp exploration with real-time filters (category, age, cost, region, duration).
  - Side-by-side camp comparison view.
  - Personal vacation and summer planning calendars (`/plans`).
  - Child-friendly mission hub (`/missions`) and submission flow (`/contributions`).
  - Parent review dashboard (`/review`) with approve/reject/request changes actions.

- **[Backend (`apps/research-ui/backend/`)](./research-ui/backend/README.md)**:
  - Built with **FastAPI** and **SQLAlchemy 2.0**.
  - JWT-based authentication with role-based permissions (`parent` vs. `child`).
  - RESTful endpoints for missions, contributions, evidence artifacts, questions, reviews, and camp planning.
  - Dual database engine support: **SQLite** for local development and **PostgreSQL (Neon)** for production serverless deployments.

---

## Quick Reference

| Action | Command | Directory |
|---|---|---|
| Run Backend (Dev) | `uvicorn main:app --reload --port 8000` | `apps/research-ui/backend` |
| Run Frontend (Dev) | `npm run dev` | `apps/research-ui/frontend` |
| Run Backend Tests | `pytest ../../tests/research_ui` | `apps/research-ui/backend` |
| Build Frontend | `npm run build` | `apps/research-ui/frontend` |
