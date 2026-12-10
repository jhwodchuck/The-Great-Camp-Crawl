# Reference Documentation (`docs/reference/`)

This directory contains developer, agent, and pipeline reference documents rendered on the MkDocs documentation site.

---

## Reference Guides

| Document | Topic | Description |
|---|---|---|
| [`grounding-rules.md`](./grounding-rules.md) | Quality & Grounding | Anti-hallucination rules, direct evidence requirements, and source verification |
| [`output-schema.md`](./output-schema.md) | Data Contracts | Canonical JSON schemas and YAML frontmatter field definitions |
| [`status-codes.md`](./status-codes.md) | Lifecycle Management | Standard lifecycle states (`candidate`, `verified`, `enriched`, `stale`) |

---

## Synchronization with System Prompts

These documentation files are mirrored directly from the agent governance rules located in [`prompts/system/`](../../prompts/system/README.md).
