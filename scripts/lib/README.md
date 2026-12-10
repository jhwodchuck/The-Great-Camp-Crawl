# Shared Script Libraries (`scripts/lib/`)

This directory contains shared Python utility modules and data structures used across the CLI tools and pipeline runners.

---

## Module Overview

| Module | Key Functionality |
|---|---|
| `search_pipeline.py` | DuckDuckGo search execution, rate limiting, and result deduplication |
| `capture_pipeline.py` | Asynchronous HTML fetching, content cleaning, and Markdown conversion |
| `candidate_normalization.py` | Raw entity parsing, field extraction, and output schema validation |
| `evidence_index.py` | Evidence indexing, content hash calculation, and path mapping |
| `followup_queue.py` | Follow-up task classification (missing overnight, missing pricing, etc.) |
| `split_queue.py` | Multi-venue detection and separate stub generator |
| `url_utils.py` | URL sanitization, canonical domain resolution, and tracking parameter removal |
| `report_ingestion.py` | Ingestion helpers for converting raw reports to normalized JSONL |
| `region_prompt_pack.py` | Geographic query definitions and region prompt expansions |
| `college_precollege_prompt_pack.py` | Pre-college specific prompt templates and domain filters |
| `common.py` | General I/O, JSONL readers/writers, and logging helpers |
