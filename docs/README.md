# MkDocs Site Documentation (`docs/`)

This directory contains the Markdown content for **The Great Camp Crawl** browsable documentation site, built with **MkDocs** and **Material for MkDocs**.

---

## Documentation Structure

```text
docs/
├── index.md                  # Site homepage and project mission
├── scope.md                  # Scope, taxonomy, and inclusion/exclusion criteria
├── methodology.md            # Breadth-first research methodology
├── workflow.md               # End-to-end multi-pass research workflow
├── discovery-pipeline.md     # In-depth deterministic discovery guide
├── coverage/                 # Geographic coverage documentation
│   ├── united-states.md      # US state-by-state coverage statistics
│   ├── canada.md             # Canadian provincial coverage
│   └── mexico.md             # Mexican state coverage
├── reference/                # Developer and pipeline reference guides
│   ├── grounding-rules.md    # Grounding & anti-hallucination rules
│   ├── output-schema.md      # Data schemas & frontmatter specs
│   └── status-codes.md       # Record lifecycle status definitions
└── camps/                    # Static site pages mirroring camp dossiers
    ├── index.md              # Global camp directory index
    ├── us/                   # US state indexes and dossiers
    ├── canada/               # Canadian provincial indexes
    └── mexico/               # Mexican state indexes
```

---

## Local Development & Preview

1. Install documentation dependencies:
   ```bash
   pip install mkdocs-material pyyaml
   ```

2. Start the local live-reloading preview server:
   ```bash
   mkdocs serve
   ```
   Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

3. Build static HTML for deployment:
   ```bash
   mkdocs build
   ```
