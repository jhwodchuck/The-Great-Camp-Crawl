# Contributing to The Great Camp Crawl

Thank you for your interest in contributing to **The Great Camp Crawl**! This repository is a breadth-first open research project and knowledge base for finding, validating, and cataloging **overnight summer camps and pre-college residential programs** across North America (US, Canada, and Mexico).

---

## Ways to Contribute

There are several ways you can contribute:
1. **Add or Enrich Camp Dossiers**: Contribute new venue dossiers or add missing details (dates, pricing, lodging) to existing records.
2. **Use the Research UI**: Submit candidate camps and complete research missions through the collaborative [Research UI application](apps/research-ui/README.md).
3. **Enhance Discovery & Automation**: Improve search scripts, parsing logic, or enrichment extractors in `scripts/`.
4. **Fix Bugs or Improve Docs**: Report issues, fix broken links, or improve documentation site pages.

---

## Dossier Contribution Standards

Before adding or updating a camp dossier in `camps/`, ensure your submission satisfies our core quality bar:

### 1. The Physical Venue Rule
- **One Markdown file per physical venue or session location.**
- Multi-campus programs (e.g., a university offering programs at two different campuses) must be documented in separate files with venue-specific lodging details.

### 2. Mandatory Overnight Verification
- Every program must have explicit evidence of **overnight lodging** (dormitories, cabins, supervised tents).
- Day-only camps are strictly out of scope. If a camp offers both day and overnight options, focus on the residential tracks.

### 3. Recent Activity Requirement
- The program must show verifiable evidence of activity within the **past 24 months**.
- Defunct or suspended programs should be marked with `status: stale` or `status: archived`.

### 4. Zero-Hallucination Grounding Policy
- All claims (costs, dates, age limits, addresses) must be grounded in direct evidence URLs captured from official camp websites or educational directories.
- See [`prompts/system/GROUNDING_RULES.md`](prompts/system/GROUNDING_RULES.md) for full citations rules.

---

## Adding a New Camp Dossier

1. **Copy the Template**:
   Start from [`templates/camp.md`](templates/camp.md).

2. **Determine File Placement**:
   Place the dossier in the appropriate regional directory:
   ```text
   camps/<country>/<region>/
   ```
   *Example*: `camps/us/tx/` or `camps/canada/on/`.

3. **Follow the Naming Convention**:
   ```text
   [camp-slug]--[country]-[region]-[city]-[venue-slug]--[record-id].md
   ```
   *Example*: `baylor-innovate-ecs--us-tx-waco-baylor-campus--cand-us-tx-waco-baylor-innovate-ecs-baylor-campus.md`.

4. **Populate Frontmatter**:
   Ensure all required YAML frontmatter fields are present (`title`, `record_id`, `country`, `region`, `city`, `website_url`, `overnight: true`, `status`).

---

## Running Tests & Validation

Before submitting a Pull Request:

1. **Run Unit Tests**:
   ```bash
   python -m pytest
   ```

2. **Validate Frontmatter Schema**:
   ```bash
   python scripts/validate_frontmatter.py
   ```

3. **Build Regional Indexes**:
   ```bash
   python scripts/generate_indexes.py
   ```

---

## Code & Pull Request Workflow

1. Fork the repository and create a feature branch (`git checkout -b feature/add-new-camp`).
2. Commit your changes with clear, descriptive commit messages.
3. Push to your fork and submit a Pull Request to `main`.
4. Continuous integration checks will run automatically to verify code quality and tests.
