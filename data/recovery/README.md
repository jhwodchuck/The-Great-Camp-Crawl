# Data Recovery (`data/recovery/`)

This directory contains disaster recovery exports, point-in-time production database dumps, and historical migration baselines.

---

## Contents

| File | Date | Description |
|---|---|---|
| `2026-08-29-prod-camps.jsonl` | 2026-08-29 | Point-in-time snapshot of production camp records used for validation, migration, and offline reconstruction |

---

## Restoration

To restore or export records from recovery snapshots into Markdown dossiers or the staging database:

```bash
python scripts/export_db_to_dossiers.py --source data/recovery/2026-08-29-prod-camps.jsonl
```
