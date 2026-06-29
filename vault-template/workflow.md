---
version: 1.0
last_updated: 2026-06-23
tags: [meta, workflow]
---
# Literature Review Workflow

> **How we work on papers.** Living document — versioned, meant to grow. For *what* the
> dissertation is, see [[CLAUDE]]. Bump `version` and add a Changelog entry when this changes.

## Two independent axes (don't conflate)

- **`status:`** — reading progress → `to-read` · `reading` · `read`
- **`tier:`** — importance to the dissertation → `unranked` · `core` · `important` · `background` · `discarded`

## Tier definitions

- **unranked** — not yet analyzed (default on import)
- **core** — central to the argument; will cite heavily
- **important** — supports / contextualizes the work
- **background** — useful reference, not central, not discarded
- **discarded** — reviewed and set aside, *with a recorded reason*

## The procedure

### Phase 1 — Collect
Capture in Zotero → import to a Literature Note (`Ctrl+P → Zotero Integration: Literature Note`).
New papers start `status: to-read`, `tier: unranked`, `analyzed: false`.
Then **pull the full PDFs into the vault**: run `python scripts/sync_zotero_pdfs.py`. It copies each
Zotero PDF to `01 Papers/<citekey>.pdf` and adds a `pdf:` link to the note — so `/analyze-paper` reads
the *full text*, not just the abstract. (PDFs are git-ignored but sync to mobile via Syncthing.)

**Zotero is the single source of truth; the vault mirrors it.** One easy funnel:
1. **Find** — `/discover <topic>` (Scout suggests papers with their arXiv ids / DOIs).
2. **Add to Zotero** — paste those ids into Zotero's **"Add by Identifier"** (gets metadata + PDF). For
   paywalled papers, use the **Chrome connector** while logged into your institution. Everything you'll
   ever cite lives in Zotero.
3. **Mirror to the vault** — **`/sync-library`** (Zotero open) creates a note + PDF for every Zotero paper
   that's missing one, using Zotero's exact Better BibTeX citekeys, and reports any drift. One command.

This keeps the vault and Zotero identical by construction — no "which has which paper" confusion.
(The old vault-only `/add-paper` was retired because it created divergence.)

### Phase 2 — Analyze one paper  →  `/analyze-paper <citekey>`
1. AI reads the paper (PDF in `01 Papers/` and/or its note) **and** re-reads [[CLAUDE]] for topic context.
2. AI fills these sections **in the paper's note**:
   - `## Method — how it works` (technique, setup, data, core idea)
   - `## Strengths & limitations`
   - `## Applicability to my dissertation` — 2–3 concrete ideas mapped to the research questions
   - `## Open questions for me`
3. AI presents a short chat summary **+ a recommended tier with reasoning**.
4. **Human discusses** — push back, ask, dig in.
5. **Human decides the tier.** AI then:
   - writes a `## Decision` block (tier · the human's rationale · date),
   - sets the `tier:` field, flips `status: read`, sets `analyzed: true`,
   - the [[Paper Triage Board]] updates automatically.

> **Hard rule:** the AI must STOP at step 3 and wait. It never sets a tier without confirmation.

### Phase 3 — Synthesize (every few papers)
AI helps build a theme **MOC**, a comparison table, and a running **gaps / contribution ideas** note.
This is what eventually crystallizes the contribution.

### Phase 4 — Monitor
[[Paper Triage Board]] shows everything by tier with counts. The command center.

## Literature-note frontmatter schema

```yaml
status: to-read|reading|read     # reading progress
tier: unranked|core|important|background|discarded   # importance
theme: []                        # one or more theme tags for clustering
analyzed: false                  # set true after /analyze-paper
```

## `## Decision` block format

```markdown
## Decision
- **Tier:** core
- **Rationale:** <the human's reason, in their words>
- **Date:** 2026-06-23
```

## Future scaling (parked — do not build until asked)
Each phase can later become a dedicated sub-agent (method-extractor, synthesizer, gap-finder) in a
multi-agent research-assistant system. `/analyze-paper` is the single-agent seed of that.

## Changelog
- **v1.0 (2026-06-23)** — Initial workflow: 4-tier ranking, `/analyze-paper` loop, human-in-the-loop rule.
