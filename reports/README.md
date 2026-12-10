# Reports & Analysis (`reports/`)

This directory stores generated discovery summaries, geographic coverage audits, pipeline run telemetry, and QA reports.

---

## Directory Structure

```text
reports/
├── qa/                       # Quality assurance reports and gap analysis documents
└── discovery/                # (Optional / Run-time) Raw discovery run summaries
```

---

## Key Reports

- **[`reports/qa/discovery_pipeline_gap_analysis.md`](./qa/discovery_pipeline_gap_analysis.md)**: In-depth gap analysis identifying coverage deficits across Canadian provinces, Mexican states, and underrepresented US specialty families.

---

## Generating Reports

Generate refreshed coverage and QA reports using:

```bash
python scripts/generate_coverage_report.py
```
