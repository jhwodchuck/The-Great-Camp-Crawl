# Templates (`templates/`)

This directory contains canonical Markdown templates used to scaffold new camp dossiers, indexes, and staging records.

---

## Templates Catalog

| Template | Target Path | Description |
|---|---|---|
| [`camp.md`](./camp.md) | `camps/{country}/{region}/*.md` | The master camp dossier template containing full YAML frontmatter, standard section headings, and evidence citation blocks |

---

## Using the Dossier Template

When adding a new camp dossier manually or via automation, copy and populate [`camp.md`](./camp.md):

```yaml
---
title: "Sample Camp Name"
record_id: "us-tx-austin-sample-camp"
camp_slug: "sample-camp"
country: "US"
region: "TX"
city: "Austin"
venue_slug: "sample-venue"
physical_address: "123 Camp Way, Austin, TX 78701"
website_url: "https://www.samplecamp.org"
program_family: "traditional"
overnight: true
status: "verified"
age_min: 8
age_max: 16
cost_tuition: 1500
currency: "USD"
---
```

Refer to [`prompts/system/OUTPUT_SCHEMA.md`](../prompts/system/OUTPUT_SCHEMA.md) for full field rules.
