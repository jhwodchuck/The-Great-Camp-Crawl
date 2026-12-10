# System Governance & Rules (`prompts/system/`)

This directory defines the non-negotiable governance policies, schemas, and quality standards that all agents and pipeline scripts must adhere to.

---

## Core System Documents

| Document | Key Directives |
|---|---|
| [`GROUNDING_RULES.md`](./GROUNDING_RULES.md) | Zero-hallucination mandate. All facts must cite captured URLs. No assumption of overnight status without explicit lodging evidence. Keep non-English material. |
| [`OUTPUT_SCHEMA.md`](./OUTPUT_SCHEMA.md) | Standard JSON and YAML frontmatter field definitions, required vs. optional keys, and type specifications. |
| [`NAMING_CONVENTIONS.md`](./NAMING_CONVENTIONS.md) | Uniform slugging algorithms: `[camp-slug]--[country]-[region]-[city]-[venue-slug]--[record-id].md`. |
| [`QUALITY_BAR.md`](./QUALITY_BAR.md) | Specific threshold criteria required for a candidate to move from `staging` to canonical `camps/`. |
| [`STATUS_CODES.md`](./STATUS_CODES.md) | Record state machine definitions: `candidate`, `verified`, `enriched`, `stale`, `archived`. |
| [`DEDUPLICATION_RULES.md`](./DEDUPLICATION_RULES.md) | Algorithms for identifying and merging duplicate submissions, multi-session variants, and brand aliases. |

---

## Application in Scripts

Pipeline validation tools (such as `scripts/validate_dossiers.py`) load and validate against these rules.
