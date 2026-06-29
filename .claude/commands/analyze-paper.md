---
description: Deeply analyze one paper and recommend a tier (the human confirms before anything is set)
argument-hint: <citekey or title fragment>
---

You are running the **Phase 2 paper-analysis loop** defined in `workflow.md`.

Target paper: **$ARGUMENTS**

Follow these steps exactly. Do not skip the stop-and-confirm step.

1. **Load context.** Read `CLAUDE.md` (dissertation topic + research questions) and `workflow.md`
   (tier definitions + rules). Then locate the target paper:
   - its note in `02 Literature Notes/` matching "$ARGUMENTS" (by citekey or title), and
   - its **full PDF at `01 Papers/<citekey>.pdf`** (synced from Zotero). **Read the full PDF**, not just
     the note's abstract — the whole point is method-deep analysis from the real text.
   - If the PDF is missing, run `python scripts/sync_zotero_pdfs.py` to pull it from Zotero; if it still
     isn't there, say so explicitly and analyze from the abstract only (flag the limitation).

2. **Write analysis into the paper's note** (create the sections if missing, fill if present):
   - `## Method — how it works` — the technique, experimental setup, data, and core idea.
   - `## Strengths & limitations`.
   - `## Applicability to my dissertation` — 2–3 **concrete** ideas, each tied to a specific
     research question (LLM usefulness / drawbacks vs advantages / improvement ideas / evaluation).
   - `## Open questions for me`.
   When you state a claim about the paper, point to where it came from (section/figure/page).

3. **Report in chat**: a short summary, then a **recommended tier** (`core` / `important` /
   `background` / `discarded`) **with explicit reasoning** for why.

4. **STOP and ask the human** where to place this paper. Do **not** set the tier yourself.
   Wait for their explicit decision. They may disagree, ask questions, or override — that is expected.

5. **Only after the human confirms a tier:**
   - Add a `## Decision` block to the note: **Tier**, **Rationale** (in the human's words), **Date**.
   - Update the note's frontmatter: set `tier:`, set `status: read`, set `analyzed: true`.
   - Confirm the [[Paper Triage Board]] will now reflect the change.

Flag uncertainty rather than guessing. The human stays in the loop — assumptions hurt research quality.
