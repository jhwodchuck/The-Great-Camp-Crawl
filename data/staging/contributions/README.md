# Staging Contributions (`data/staging/contributions/`)

This directory holds candidate payloads submitted through the **Research UI** application by users (children and parents) working on research missions.

---

## Payload Format

Each submission is stored as a JSON document containing:
- `mission_id`: Associated research mission ID
- `contributor`: User ID or username of the contributor
- `camp_name`: Name of the program or camp
- `website_url`: Primary official URL
- `evidence`: URLs, text snippets, and user notes
- `status`: Verification state (`pending_review`, `approved`, `needs_revision`)

---

## Example
See [`contrib-1-camp-happy-trails.json`](./contrib-1-camp-happy-trails.json) for a sample submission payload.
