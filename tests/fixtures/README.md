# Test Fixtures (`tests/fixtures/`)

This directory contains static, deterministic test fixtures allowing the test suite to run offline without hitting external networks or live search engines.

---

## Fixture Subdirectories

| Directory | Format | Description |
|---|---|---|
| `ddg/` | HTML, JSON | Mock DuckDuckGo Instant Answer and Lite HTML search responses |
| `evidence/` | JSON | Sample evidence index records for indexing tests |
| `html/` | HTML | Sample camp and pre-college web pages for parser testing |
| `markdown/` | Markdown | Sample captured markdown evidence articles |
| `normalized/` | JSON | Pre-computed normalized candidate records for pipeline validation |
