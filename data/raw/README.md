# Raw Evidence Captures (`data/raw/`)

This directory contains raw, unaltered web captures, crawl responses, and search logs collected during discovery pipeline executions.

---

## Auditability & Evidence Preservation

In strict alignment with [`prompts/system/GROUNDING_RULES.md`](../../prompts/system/GROUNDING_RULES.md):
- **Raw evidence is preserved for auditability.**
- No facts may be asserted in dossiers that cannot be traced back to preserved raw HTML or text snapshots.
- Stored pages serve as proof of overnight accommodations, pricing, dates, and active operations within the past 24 months.

---

## Directory Structure

```text
data/raw/
├── discovery-runs/             # Timestamped or named discovery run outputs
│   └── <run-id>/
│       ├── queries.jsonl       # Search queries executed and query timestamps
│       ├── search_results.jsonl# DuckDuckGo Instant Answer / HTML search returns
│       ├── capture_manifest.jsonl # URLs scheduled and fetched
│       └── run.json            # Pipeline run configuration and telemetry
└── evidence-pages/
    ├── html/                   # Raw unmodified HTML source captures (*.html)
    └── text/                   # Cleaned Markdown extracts for LLM digestion (*.md)
```

---

## Pipeline Ingestion

To generate new raw captures:

```bash
python scripts/run_discovery_pipeline.py "query" --run-id <run-id> --country US --region TX
```
