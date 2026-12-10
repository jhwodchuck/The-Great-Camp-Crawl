# Coverage Documentation (`docs/coverage/`)

This directory holds documentation pages detailing the geographic breadth and coverage statistics of **The Great Camp Crawl**.

---

## Coverage Pages

| Document | Geography | Contents |
|---|---|---|
| [`united-states.md`](./united-states.md) | United States | State-by-state counts, program families represented, coverage heatmaps |
| [`canada.md`](./canada.md) | Canada | Provincial coverage breakdown (BC, NS, ON, SK), bilingual status |
| [`mexico.md`](./mexico.md) | Mexico | Coverage across Mexican states (BCS, GTO, JAL, MEX), regional hub analysis |

---

## Updating Coverage Data

Coverage statistics are recalculated and synced using:

```bash
python scripts/generate_coverage_report.py
```
