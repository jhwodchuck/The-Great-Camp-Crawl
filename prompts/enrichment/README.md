# Enrichment Prompts (`prompts/enrichment/`)

This directory contains targeted prompt templates for focused, attribute-specific enrichment passes on candidate records.

---

## Specialized Enrichers

Rather than asking an LLM to enrich every attribute at once, enrichment is decoupled into modular, high-accuracy passes:

| Prompt | Responsibility | Targeted Fields |
|---|---|---|
| [`01-pricing-enricher.md`](./01-pricing-enricher.md) | Tuition & Financial Aid | `cost_tuition`, `cost_deposit`, `financial_aid_available`, `refund_policy` |
| [`02-duration-enricher.md`](./02-duration-enricher.md) | Schedule & Sessions | `session_durations`, `start_date`, `end_date`, `minimum_stay_weeks` |
| [`03-age-grade-enricher.md`](./03-age-grade-enricher.md) | Eligibility Demographics | `age_min`, `age_max`, `grade_min`, `grade_max`, `gender_policy` |
| [`04-contact-enricher.md`](./04-contact-enricher.md) | Contact & Venue Info | `physical_address`, `contact_email`, `contact_phone`, `director_name` |
| [`05-program-taxonomy-enricher.md`](./05-program-taxonomy-enricher.md) | Categorization & Tags | `program_family`, `subcategories`, `activities_offered`, `accreditations` |

---

## Execution

Enrichment prompts can be run via Python scripts using:

```bash
python scripts/triage_candidates_with_llm.py --mode enrich
```
