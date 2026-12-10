# Docs Camp Directory (`docs/camps/`)

This directory contains the documentation pages and static indexes used by **MkDocs** to present the camp knowledge base online.

---

## Hierarchy

- [`index.md`](./index.md): Main camp directory landing page with navigation links to all regions.
- `us/`: United States state landing pages (e.g., `us/tx.md`, `us/ca.md`) and mirrored dossiers.
- `canada/`: Canadian provincial landing pages (e.g., `canada/on.md`, `canada/bc.md`).
- `mexico/`: Mexican state landing pages (e.g., `mexico/jal.md`, `mexico/mex.md`).

---

## Build Synchronization

Files in this directory are synchronized with the canonical dossier records in [`camps/`](../../camps/README.md) using the synchronization script:

```bash
python scripts/sync_docs_camps.py
```
