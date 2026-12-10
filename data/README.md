# Data Directory (`data/`)

This directory houses all pipeline data across the research and ingestion lifecycle, from raw web evidence to normalized candidate queues and recovery snapshots.

---

## Data Lifecycle Flow

```text
[ Seed Queries ] (data/seed-queries/)
       │
       ▼
[ Raw Capture & Crawl ] (data/raw/)
       │  - HTML pages & Markdown extracts
       │  - DuckDuckGo search results & query logs
       ▼
[ Staging & Triage ] (data/staging/)
       │  - Candidate queues & multi-venue split tasks
       │  - Contributions from Research UI
       ▼
[ Normalized Index ] (data/normalized/)
       │  - evidence_index.jsonl
       ▼
[ Canonical Dossiers ] (camps/)
```

---

## Subdirectories

| Directory | Purpose | Contents |
|---|---|---|
| [`data/raw/`](./raw/README.md) | Immutable evidence captures | Downloaded HTML pages, extracted Markdown text, and search run logs |
| [`data/staging/`](./staging/README.md) | Intermediate workflow queues | Discovery candidates, follow-up queues, contribution submissions |
| [`data/staging/contributions/`](./staging/contributions/README.md) | User submitted camps | JSON payloads generated from the Research UI collaboration app |
| [`data/staging/review-queue/`](./staging/review-queue/README.md) | Pending verification items | Candidates awaiting review before promotion to canonical dossiers |
| [`data/normalized/`](./normalized/README.md) | Cleaned structured data | Global evidence indexes and normalized schema records |
| [`data/recovery/`](./recovery/README.md) | Point-in-time snapshots | Database backups and disaster recovery exports |
| [`data/seed-queries/`](./seed-queries/README.md) | Discovery search inputs | Curated search query lists and exclusion filter lists |

---

## Storage & Git Rules

- High-volume raw HTML and text extractions under `data/raw/` are gitignored when exceeding repo limits, while indices and query logs are preserved for full auditability.
- Files under `data/recovery/` serve as frozen recovery baselines.
