# Canonical Camp Dossiers (`camps/`)

This directory is the primary knowledge base for **The Great Camp Crawl**. It houses individual Markdown dossiers for verified and candidate overnight programs across North America.

---

## Core Principle: One Dossier Per Physical Venue

To ensure high data quality and avoid conflating distinct facilities:
- **One Markdown file per physical venue or session location.**
- Multi-campus programs (e.g., universities hosting programs across multiple campuses) are split into separate dossiers with specific venue information.
- Programs must show evidence of activity within the **past 24 months**.
- Overnight status must be documented with explicit lodging/dormitory evidence.

---

## Directory Organization

Dossiers are partitioned hierarchically by country and administrative division (state/province):

```text
camps/
├── canada/               # Canadian Provinces
│   ├── bc/               # British Columbia
│   ├── ns/               # Nova Scotia
│   ├── on/               # Ontario
│   └── sk/               # Saskatchewan
├── mexico/               # Mexican States
│   ├── bcs/              # Baja California Sur
│   ├── gto/              # Guanajuato
│   ├── jal/              # Jalisco
│   └── mex/              # Estado de México
└── us/                   # United States (42 states covered)
    ├── ak/ ... tx/ ... wi/
```

---

## Dossier Naming Convention

Every dossier file follows a strict slugging pattern defined in [`prompts/system/NAMING_CONVENTIONS.md`](../prompts/system/NAMING_CONVENTIONS.md):

```text
[camp-slug]--[country]-[region]-[city]-[venue-slug]--[record-id].md
```

### Example
```text
camps/us/tx/academy-for-robotics--us-tx-austin-ut-austin-campus--cand-us-tx-austin-academy-for-robotics-ut-austin-campus.md
```

---

## Dossier Structure & Schema

Each dossier conforms to the template in [`templates/camp.md`](../templates/camp.md) and contains:

1. **YAML Frontmatter**: Machine-readable metadata (title, program family, country, region, city, coordinates, website URL, age ranges, pricing tier, overnight flag, verification status).
2. **Overview**: Background description of the camp and host organization.
3. **Programs & Sessions**: Breakdown of specific tracks, dates, and session lengths.
4. **Venue & Lodging**: Residential accommodations, dining, campus layout, and supervision.
5. **Tuition & Financial Aid**: Cost breakdown, deposits, scholarships, and refund terms.
6. **Eligibility**: Age/grade criteria, prerequisites, application requirements.
7. **Evidence & Sources**: Links to official pages, capture archives, and last-verified timestamps.

---

## Regional Navigation

- **[Canada Dossiers](./canada/README.md)** (BC, NS, ON, SK)
- **[Mexico Dossiers](./mexico/README.md)** (BCS, GTO, JAL, MEX)
- **[United States Dossiers](./us/README.md)** (42 States)
