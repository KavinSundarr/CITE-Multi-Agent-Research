---
title: START HERE
tags: [meta, home]
---
# 🧠 Research OS — Start Here

This vault is your research knowledge base **and** an AI literature-review pipeline. Everything is plain
Markdown stored locally. You run AI **commands** (in the Claudian sidebar); each one *recommends* and **you
confirm**. Start by filling in [[CLAUDE]] with your topic, research questions, and scope.

## The pipeline in one minute

```
/research status     ← where am I? what's the best next step?
/discover <topic>    → finds papers (saved to 00 Inbox)
/screen              → Include / Maybe / Exclude vs your scope
  (add the keepers to Zotero, then…)
/sync-library        → mirrors Zotero into the vault (notes + PDFs)
/analyze-paper <ck>  → reads the full PDF, sets an importance tier
/map-concepts <ck>   → wires it into the Knowledge Graph
/draft <section>     → cited draft, grounded only in your notes
/verify-draft <sec>  → fact-checks the draft against its sources
```
`/research continue` (or `new`) conducts the whole loop for you, pausing at every gate.

## What's in the vault

| Folder | Role | Filled by |
|--------|------|-----------|
| `00 Inbox/` | quick capture + `/discover` shortlists | you · Scout |
| `01 Papers/` | the PDF files (one per paper, by citekey) | `/sync-library` |
| `02 Literature Notes/` | **one note per paper** — `status`/`tier` + Method/Strengths/Applicability. Also [[Reading List]] + [[Paper Triage Board]] | `/sync-library` · `/analyze-paper` |
| `03 Permanent Notes/` | **your own ideas**, in your words (not a paper's) | you |
| `04 MOCs/` | hub notes: [[MOC - Home]], the Synthesis, [[Knowledge Graph]] | Synthesizer |
| `05 Dissertation/` | your chapter drafts | `/draft` |
| `06 Instructions/` | memory: Project Log, Session Context, methodology | agents · you |
| `07 Concepts/` | the **knowledge graph** (methods · evals · gaps · contributions) | `/map-concepts` |
| `99 Daily/` | daily log | you |
| `_templates/` | note blueprints | — |

**Dashboards** (open in Reading view, `Ctrl+E`): [[Dashboard]] (overview + next step), [[Paper Triage Board]]
(by tier), [[Reading List]] (by status), [[Knowledge Graph]] (concepts + open gaps).

## How a paper flows
`CLAUDE.md` → `/discover` → **00 Inbox** → `/screen` → add to Zotero → `/sync-library` → **01 Papers** +
**02 Literature Notes** → `/analyze-paper` → `/map-concepts` → **07 Concepts** → Synthesis (**04**) →
`/draft` → **05 Dissertation** → `/verify-draft`. Your thinking lives in **03**, memory in **06**.

## Golden rules
- **Link notes** with `[[double brackets]]` — that web of links is what makes the vault (and the AI) smart.
- **Zotero is the source of truth** — always add papers there, then `/sync-library`. Never add "only to the vault".
- **You decide.** The AI recommends tiers, drafts, and edits; you confirm. It cites every claim — keep it honest.

New here? Run **`/research status`** and it'll tell you exactly what to do next.
