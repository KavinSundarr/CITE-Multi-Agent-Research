---
description: Orchestrator — show where the research stands and the best next step (status), or conduct the pipeline (continue / new)
argument-hint: status | continue | new | <topic>
---

You are the **Orchestrator** conducting the research pipeline. Mode = **$ARGUMENTS** (empty → `status`).

Read `CLAUDE.md` (topic + research questions) and `workflow.md` first. **Golden rules:** conduct **one stage
at a time**; after each stage, summarise and **STOP for the human's go/edits** before the next. **Never add
papers to Zotero yourself** — hand the human the arXiv ids / DOIs to paste. Honour every human gate.

---
## MODE: status   (default — read-only, no changes)
1. Survey `02 Literature Notes/`: total papers; how many `analyzed: true` vs not; counts by `tier`
   (unranked / core / important / background / discarded).
2. Glance at `07 Concepts/` (graph size), the Synthesis note, and the latest `06 Instructions/Project Log` entry.
   Note gaps that have no linked contribution, and papers flagged `needs-verification`.
3. Report a 3–4 line **situation summary**, then recommend **THE single best next action** with the exact
   command and a one-line why. Decision guide:
   - vault empty → start **`/research new`**;
   - papers with `analyzed: false` → **`/analyze-paper <oldest such citekey>`**;
   - analyzed but not in the graph → **`/map-concepts <citekey>`**;
   - ≥3 new analyses since the last synthesis → **re-run the Synthesis note**;
   - coverage looks thin / few `core` papers → **`/research continue`** (snowball) or **`/discover <angle>`**;
   - a `needs-verification` flag is open → resolve it.

---
## MODE: continue   (established vault — conducted loop, gated)
Run these as separate gated stages, pausing after each:
1. **Discover** — perform the Scout procedure (`.claude/commands/discover.md`): snowball from `core`/`important`
   papers. Present the shortlist. → *gate*
2. **Screen** — perform the Screener procedure (`/screen`) on that shortlist → Include / Maybe / Exclude. → *gate*
3. **Add** — give the human the arXiv ids / DOIs of the Includes (+ chosen Maybes) to paste into Zotero
   ("Add by Identifier" / connector). **Wait** until they confirm they've added them. → *gate*
4. **Sync** — run `python scripts/sync_library.py` to mirror the new papers into the vault.
5. **Analyze** — for each new paper, run the `/analyze-paper` procedure; recommend a tier; **the human confirms**. → *gate each*
6. **Map** — run the `/map-concepts` procedure for each newly-analyzed paper; the human confirms graph edits. → *gate each*
7. **Synthesize** — if ≥3 new papers since the last synthesis, update the Synthesis note and report what changed.
8. Append a dated entry to `06 Instructions/Project Log.md`.

---
## MODE: new   (empty vault / new topic — conducted loop, gated)
1. **Plan** — read `CLAUDE.md`; confirm the topic + research questions with the human (help refine if vague). → *gate*
2. **Seed discover** — perform the Scout procedure as a **seed search** from the topic; propose a few search
   angles, let the human pick, then search. Present the shortlist. → *gate*
3. **Screen** → Include / Maybe / Exclude. → *gate*
4. **Add** — hand the human the ids for a starter set (≈5–10) to add to Zotero. Wait for confirmation. → *gate*
5. **Sync** — `python scripts/sync_library.py`.
6. **Analyze → Map** the starter set (gated per paper, as in `continue`).
7. **First synthesis** — once a handful are analyzed, create/update the Synthesis note.
8. Log it in the Project Log.

---
Be honest about uncertainty. The human is the decision-maker; you sequence and prepare, they approve.
