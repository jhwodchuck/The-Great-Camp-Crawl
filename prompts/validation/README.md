# Validation Prompts (`prompts/validation/`)

This directory contains prompt specifications for auditing and validating candidate records before promotion to the canonical knowledge base.

---

## Validation Gatekeepers

| Validator | Gate Criteria | Action on Failure |
|---|---|---|
| [`01-overnight-validator.md`](./01-overnight-validator.md) | Confirms explicit sleeping facilities (cabins, dorms, supervised lodging) | Reject if day-only; mark as pending if unclear |
| [`02-venue-validator.md`](./02-venue-validator.md) | Confirms exact physical facility/campus address (not PO Box or agency office) | Flag for venue split or geographic disambiguation |
| [`03-recent-activity-validator.md`](./03-recent-activity-validator.md) | Verifies active session offerings or updates in the past 24 months | Mark record as `stale` or `inactive` |
| [`04-duplicate-reviewer.md`](./04-duplicate-reviewer.md) | Inspects geographic coordinates, aliases, and domains for duplicates | Merge candidate records or create multi-venue splits |

---

## Verification Policy

All validators require explicit evidence citations. Inferences without citations are strictly rejected under [`prompts/system/GROUNDING_RULES.md`](../system/GROUNDING_RULES.md).
