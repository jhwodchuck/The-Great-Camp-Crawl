# Seed Queries (`data/seed-queries/`)

This directory contains curated query lists and exclusion filter lists used to seed breadth-first discovery runs across different countries, languages, and program families.

---

## Query Files

| File | Target Focus | Language | Description |
|---|---|---|---|
| `us-college-precollege-national.txt` | US University Programs | English | Targeted `.edu` residential pre-college queries across all 50 states |
| `us-specialty-long-duration.txt` | US Long-Duration Camps | English | Queries targeting 2-week, 4-week, and full-season residential camps |
| `canada-french-residential.txt` | Canadian French Camps | French | Queries for sleepaway camps in Quebec, New Brunswick, and French Ontario |
| `mexico-residential-spanish.txt` | Mexican Overnight Camps | Spanish | Queries for *campamentos de verano residenciales* across Mexican states |
| `common-deny-hosts.txt` | Filter Rules | - | Blacklist of generic aggregators, ad networks, and paywalled directory sites |

---

## Usage in Pipeline

Feed a query file into the batch search runner:

```bash
python scripts/search_duckduckgo.py   --query-file data/seed-queries/us-college-precollege-national.txt   --output reports/discovery/college_precollege_raw.jsonl
```
