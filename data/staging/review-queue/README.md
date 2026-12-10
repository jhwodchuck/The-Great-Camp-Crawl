# Review Queue (`data/staging/review-queue/`)

This directory contains records queued for human or high-reasoning LLM review before promotion into the canonical `camps/` knowledge base.

---

## Review Criteria

A candidate in the review queue must satisfy three core checks:
1. **Overnight Validation**: Confirmed residential accommodations (dormitories, cabins, tents). Day-only programs must be flagged and moved to out-of-scope.
2. **Physical Venue Validation**: Must identify a specific physical facility or campus address (not a corporate HQ or PO Box).
3. **Recent Activity Validation**: Verified active operations within the past 24 months.

See [`prompts/system/QUALITY_BAR.md`](../../prompts/system/QUALITY_BAR.md) for full acceptance thresholds.
