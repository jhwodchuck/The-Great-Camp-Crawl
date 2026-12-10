# Staging & Workflow Queues (`data/staging/`)

This directory manages intermediate candidate queues, triage states, and ingestion hand-offs between discovery and final publication.

---

## Directory Structure

```text
data/staging/
├── discovered-candidates.jsonl # Candidate pool extracted from raw search runs
├── contributions/              # Crowdsourced/UI-submitted camp candidate payloads
└── review-queue/               # Triage queue for camps requiring manual/editorial review
```

---

## Candidate Lifecycle in Staging

1. **Extraction**: Raw search results are parsed and normalized into candidate records in `discovered-candidates.jsonl`.
2. **Splitting**: Multi-campus programs are split using `scripts/split_multi_venue_candidates.py`.
3. **Queue Generation**: Incomplete records are assigned to follow-up queues via `scripts/generate_followup_queue.py`.
4. **Promotion**: Once validated for overnight status and physical venue, records are rendered into canonical dossiers in `camps/`.
