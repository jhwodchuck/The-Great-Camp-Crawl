# Automation Scripts (`scripts/`)

This directory contains the Python CLI tools and automation pipelines powering **The Great Camp Crawl**.

---

## Scripts Catalog (42 Utilities)

### 1. Discovery & Search Runners
| Script | Description | Primary Inputs / Flags |
|---|---|---|
| `run_discovery_pipeline.py` | End-to-end discovery orchestrator: search -> capture -> index -> normalize -> queue | `"query" --run-id <id> --country <CC> --region <REG>` |
| `run_full_discovery_cycle.py` | Multi-query, multi-region discovery batch runner across geographies | `--config`, `--country`, `--region` |
| `run_college_precollege_nationwide.py` | Automated nationwide search across all 50 US states for university pre-college programs | `--output-dir`, `--max-results` |
| `search_duckduckgo.py` | Deterministic DuckDuckGo Instant Answer / HTML search engine scraper | `"query" --output <path> --query-log <path>` |
| `search_batch.py` | Batch query runner supporting rate limiting, logging, and timeouts | `--queries <file>`, `--output <file>` |
| `batch_search.py` | Legacy bulk query runner for processing seed query text files | `--input <file>`, `--out <file>` |
| `search_searxng.py` | Targeted SearXNG metasearch query client | `"query" --instance <url>` |
| `run_batch_searxng.py` | Multi-query batch execution engine against SearXNG instances | `--query-file <file>`, `--output <path>` |
| `search_searxng_chunked.py` | Chunked SearXNG query runner with connection pooling and retries | `--queries <file>`, `--chunk-size 10` |
| `google_search_via_chrome.py` | Headless Chrome Google search query executor for high-verification lookups | `"query" --headless` |
| `scrape_aca_directory.py` | Scraper for the American Camp Association (ACA) online directory | `--state <ST>`, `--output <path>` |
| `scrape_aca_via_chrome.py` | Chrome-driven scraper for ACA interactive directory listings | `--state <ST>`, `--headless` |
| `discover_and_capture.py` | Combined runner that executes discovery queries and immediately captures target pages | `--query <str>`, `--run-id <id>` |
| `ddg_discovery_to_candidate_schema.py` | Direct converter from raw DuckDuckGo search hits to repository candidate schema | `--input <jsonl>`, `--output <jsonl>` |

### 2. Capture, Evidence & Triage
| Script | Description | Primary Inputs / Flags |
|---|---|---|
| `capture_evidence.py` | Downloads HTML pages and extracts clean Markdown text snapshots | `--manifest <file>`, `--html-dir <dir>` |
| `capture_candidate_evidence.py` | Fetches evidence pages specifically for newly identified candidate URLs | `--candidates <file>` |
| `capture_to_evidence_index.py` | Downloads evidence and indexes entries directly into `evidence_index.jsonl` | `--url <url>`, `--index <file>` |
| `capture_triaged_camps.py` | Downloads evidence pages for candidates marked as `likely_camp` | `--triage-file <file>` |
| `html_to_markdown.py` | HTML to Markdown conversion utility using BeautifulSoup | `--input <html_file>`, `--output <md_file>` |
| `triage_candidates_with_llm.py` | Fast LLM triage filter evaluating overnight status and physical venue validity | `--input <jsonl>`, `--output <jsonl>` |
| `split_multi_venue_candidates.py` | Detects multi-campus programs and generates separate venue stubs | `--input <jsonl>`, `--output <jsonl>` |
| `generate_followup_queue.py` | Builds prioritized follow-up task queues for records missing critical attributes | `--input <jsonl>`, `--output <jsonl>` |
| `build_pending_dossier_queries.py` | Generates targeted search queries for unresolved candidate camps | `--staging <dir>`, `--output <queries.txt>` |
| `build_pending_dossier_resolution_report.py` | Summarizes resolution and verification progress on pending candidate dossiers | `--staging <dir>`, `--output <report.md>` |
| `ingest_discovery_reports.py` | Ingests legacy or external discovery JSON reports into staging queues | `--report <file>`, `--queue <file>` |
| `normalize_existing_discovery_report.py` | Normalizes external discovery reports into project schema | `--input <file>`, `--output <file>` |

### 3. Multi-Phase Attribute Enrichment
| Script | Description | Primary Inputs / Flags |
|---|---|---|
| `run_enrichment_pipeline.py` | Master orchestrator running multi-phase candidate enrichment | `--input <jsonl>`, `--phases 2,3,4` |
| `run_enrichment_phase2.py` | Phase 2 enrichment: Official program page extraction and verification | `--input <jsonl>`, `--output <jsonl>` |
| `run_enrichment_phase3_pricing.py` | Phase 3 enrichment: Deep tuition, deposit, and financial aid extraction | `--input <jsonl>`, `--output <jsonl>` |
| `run_enrichment_phase4_contact.py` | Phase 4 enrichment: Physical address, contact phone/email, and director info | `--input <jsonl>`, `--output <jsonl>` |
| `run_enrichment_phase4_demographics.py` | Phase 4 enrichment: Age brackets, grade levels, and gender policies | `--input <jsonl>`, `--output <jsonl>` |
| `enrich_camps_with_llm.py` | LLM-assisted batch enrichment using cached evidence pages | `--candidates <file>`, `--model <name>` |
| `enrich_local_no_db.py` | Local offline enrichment without requiring a database connection | `--input <jsonl>`, `--output <jsonl>` |
| `dump_enrichment_payload.py` | Dumps the complete enrichment context/prompt payload for a single record to JSON | `--record-id <id>`, `--output <file>` |
| `apply_enrichment_jsonl.py` | Applies enrichment JSONL updates to the database with transaction isolation | `--input <jsonl>`, `--db-url <url>` |

### 4. Database Sync & Dossier Generation
| Script | Description | Primary Inputs / Flags |
|---|---|---|
| `import_dossiers_to_db.py` | Imports camp dossiers from `camps/**/*.md` and candidates into the database | `--db-url <url>` |
| `export_db_to_dossiers.py` | Exports database camp records back to canonical Markdown dossier files in `camps/` | `--db-url <url>`, `--dest-dir camps/` |
| `export_contributions.py` | Exports Research UI contributions to staging queues or markdown dossiers | `--db-url <url>`, `--output-dir <path>` |
| `render_json_dump_to_md.py` | Converts JSON candidate dumps directly to dossier markdown files | `--dump <jsonl>`, `--out-dir <dir>` |

### 5. Prompt Packs, Validation & Site Building
| Script | Description | Primary Inputs / Flags |
|---|---|---|
| `generate_region_discovery_prompt_pack.py` | Generates region-specific discovery prompts from seed templates | `--country <CC>`, `--region <REG>` |
| `generate_college_precollege_prompt_pack.py` | Generates university-specific pre-college prompt packs | `--state <ST>`, `--output <dir>` |
| `run_region_prompts.py` | Executes region discovery prompt packs via search engines | `--pack-dir <dir>`, `--output <dir>` |
| `run_query_file_fanout.py` | Fans out query seed files across multiple regions and search engines | `--query-file <file>`, `--regions <list>` |
| `build_mkdocs.py` | Prepares MkDocs site by copying dossiers, generating regional indexes, and updating nav | Run before `mkdocs build` |
| `generate_indexes.py` | Generates browsable markdown regional indexes in `docs/camps/` | Run to sync index pages |
| `validate_frontmatter.py` | Validates YAML frontmatter across all dossiers against schema rules | `--camps-dir camps/` |

---

## Shared Script Libraries (`scripts/lib/`)

Internal utility modules powering these scripts (search, capture, URL handling, evidence indexing) are documented in [`scripts/lib/README.md`](./lib/README.md).

---

## Environment Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements-discovery.txt
```
