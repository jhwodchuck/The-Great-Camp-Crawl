# Test Suite (`tests/`)

This directory contains the automated test suite for **The Great Camp Crawl**, covering discovery pipelines, candidate normalization, queue splitting, URL utilities, and backend REST APIs.

---

## Running Tests

Run the full test suite using **pytest**:

```bash
# Run all tests
python -m pytest

# Run with verbose output
python -m pytest -v

# Run only research UI backend tests
python -m pytest tests/research_ui/

# Run only pipeline tests
python -m pytest tests/test_pipeline_runner.py tests/test_normalization.py
```

---

## Directory Structure

```text
tests/
├── conftest.py             # Shared pytest fixtures and test setup
├── test_search_pipeline.py # Unit tests for DuckDuckGo search execution
├── test_capture_and_index.py # Tests for HTML capture & evidence indexing
├── test_normalization.py   # Tests for candidate record schema normalization
├── test_followup_and_split.py # Tests for multi-venue splits and followups
├── test_url_utils.py       # Tests for URL cleaning and domain resolution
├── fixtures/               # Offline test data (mock HTML, DDG JSON, etc.)
└── research_ui/            # FastAPI backend integration and unit tests
```

---

## Test Subdirectories

- **[`tests/fixtures/`](./fixtures/README.md)**: Offline mocks and static test assets.
- **[`tests/research_ui/`](./research_ui/README.md)**: FastAPI route and database integration tests.
