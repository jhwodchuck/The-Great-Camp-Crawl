# Discovery Prompts (`prompts/discovery/`)

This directory contains prompts that guide LLMs and web search agents through the discovery, identification, and initial triage of overnight camps and pre-college programs.

---

## The Discovery Prompt Chain

The discovery workflow executes as a sequential prompt chain:

```text
00-db-connection.md       # Database setup and connection parameters
        │
        ▼
00-save-contract.md       # Candidate save contract and return formats
        │
        ▼
01-gap-analysis.md        # Geographic, demographic, and category gap analysis
        │
        ▼
02-find-candidates.md     # Web and directory candidate discovery instructions
        │  └── 02b-web-llm-agent-prompts.md # Autonomous search agent queries
        ▼
03-triage.md              # Fast filter for overnight eligibility & venue checks
        │
        ▼
04-enrichment-workflow.md # Hand-off criteria to attribute enrichment
        │
        ▼
05-validation-workflow.md # Final verification gate before publishing
```

---

## Autonomous Web Agent Prompts

[`02b-web-llm-agent-prompts.md`](./02b-web-llm-agent-prompts.md) provides specialized prompt recipes for browser-equipped LLMs (such as Google Antigravity or Perplexity) to search university portals, youth associations, and state registries.
