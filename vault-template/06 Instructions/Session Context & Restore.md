---
title: "Session Context & Restore"
tags: [meta, restore]
---
# 🧩 Session Context & Restore

> A self-contained account of how this project is set up, so a fresh AI session — or you after a break —
> can fully restore context without the original chat. **Read order to resume:** [[CLAUDE]] → [[workflow]]
> → this file → [[Paper Triage Board]]. Keep it updated as the project evolves.

## 1. Who & what
- **Researcher:** [you / role]
- **Project:** [working title] — see [[CLAUDE]] for the topic, research questions, scope, and contribution.
- **Vault:** [path]

## 2. Tooling set up
- Obsidian + Claudian (Claude inside the vault) · Zotero (+ Better BibTeX) as the single source of truth ·
  Zotero Integration (import) · Dataview (dashboards) · Semantic Scholar MCP (discovery) · git (restore points).

## 3. How the pipeline works
`/research` orchestrates: discover → screen → add-to-Zotero → `/sync-library` → analyze → map → synthesize →
draft → verify. Each stage is human-gated. See [[workflow]] and the command reference in the repo's `docs/`.

## 4. Conventions
- Papers ranked by `tier` (unranked/core/important/background/discarded) — see [[Paper Triage Board]].
- Concepts (methods/eval/gaps/contributions) live in `07 Concepts/` as a [[Knowledge Graph]].
- Zotero is authoritative; the vault mirrors it. Never add papers in two places.

## 5. Restore / revert
- Resume context: read the four files in the order above.
- Revert: `git` history (commit per change). See the repo README.
