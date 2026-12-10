# Prompt Engineering Architecture (`prompts/`)

This directory contains the structured prompts, agent contracts, grounding rules, and evaluation criteria for **The Great Camp Crawl** AI pipeline.

---

## Architecture Overview

```text
prompts/
├── system/                   # Core system rules, schemas, naming, deduplication
│   ├── GROUNDING_RULES.md    # Anti-hallucination & direct citation policy
│   ├── OUTPUT_SCHEMA.md      # Pydantic/JSON schema & frontmatter contracts
│   ├── NAMING_CONVENTIONS.md # Slugging, IDs, and file naming standards
│   ├── QUALITY_BAR.md        # Minimum standards for promotion
│   ├── STATUS_CODES.md       # State transition rules
│   └── DEDUPLICATION_RULES.md# Entity resolution and alias deduplication
├── discovery/                # Breadth-first candidate discovery prompts
│   ├── 00-db-connection.md ... 05-validation-workflow.md
│   └── 02b-web-llm-agent-prompts.md # Autonomous search prompts
├── enrichment/               # Targeted attribute enrichment prompts
│   ├── 01-pricing-enricher.md
│   ├── 02-duration-enricher.md
│   ├── 03-age-grade-enricher.md
│   ├── 04-contact-enricher.md
│   └── 05-program-taxonomy-enricher.md
└── validation/               # Verification & audit prompts
    ├── 01-overnight-validator.md
    ├── 02-venue-validator.md
    ├── 03-recent-activity-validator.md
    └── 04-duplicate-reviewer.md
```

---

## Prompt Subdirectories

- **[`prompts/system/`](./system/README.md)**: Foundational grounding and quality governance rules.
- **[`prompts/discovery/`](./discovery/README.md)**: Discovery agent workflows for unearthing programs.
- **[`prompts/enrichment/`](./enrichment/README.md)**: Deep-dive agents for pricing, duration, and eligibility.
- **[`prompts/validation/`](./validation/README.md)**: QA checks for overnight lodging, physical venues, and activity.
