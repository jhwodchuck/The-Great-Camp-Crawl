# Assets (`assets/`)

This directory contains visual brand assets, logos, and iconography for **The Great Camp Crawl**.

---

## Contents

| File | Type | Description | Primary Usage |
|---|---|---|---|
| [`logo.svg`](./logo.svg) | SVG Image | Official vector logo featuring campfire, tent, and nature motifs | MkDocs theme header, GitHub `README.md`, Research UI navbar |

---

## Usage Guidelines

- **GitHub Headers**: Embedded in the root [`README.md`](../README.md) with `<p align="center"><img src="assets/logo.svg" width="360" /></p>`.
- **MkDocs Documentation Site**: Referenced in [`mkdocs.yml`](../mkdocs.yml) under `theme.logo: assets/logo.svg`.
- **UI Applications**: Exported or served directly from public asset directories in [`apps/research-ui/frontend/public/`](../apps/research-ui/frontend/public/).

When adding new graphics or diagrams, prefer vector SVG format or compressed WebP/PNG formats to ensure fast page loads on GitHub and documentation sites.
