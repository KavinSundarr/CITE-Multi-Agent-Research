# Extending Research OS — and trying your own methods

Research OS is deliberately **hackable**. The whole pipeline is plain Markdown (`.claude/commands` and
`.claude/agents`) plus a few small Python scripts. There's no compiled core — if you can edit a text file,
you can change how the system behaves. This guide shows how to customize it and how to fold in techniques
from other research systems (with [STORM](https://github.com/stanford-oval/storm) as a worked example).

> Keep the **principles** when you extend: human-in-the-loop (recommend, don't auto-decide), and grounded +
> cited output. They're what make the system trustworthy.

---

## Quick customizations (no new files)

- **Your topic & scope** — edit `CLAUDE.md`. Everything reads it: the research questions, and the
  Include/Maybe/Exclude **scope** that `/screen` applies. This alone re-targets the whole system to a new field.
- **Screening criteria** — `CLAUDE.md`'s Scope section *is* the screener's rulebook. Make it as strict or
  broad as you like.
- **Tiers** — the importance scheme (`core/important/background/discarded`) lives in `CLAUDE.md` + `workflow.md`.
  Rename or re-define them; the dashboards and `/analyze-paper` follow.
- **Draft sections** — `.claude/commands/draft.md` lists the section types (`lit-review`, `rq1`, `gaps`,
  `outline`). Add your own (e.g. `methodology`, `discussion`) by adding a bullet describing what to pull from.

## Editing an agent

Each agent is a Markdown file with a short description and instructions. To change *how* a paper is analyzed,
edit `.claude/agents/critic.md` or the `/analyze-paper` command — change the sections it writes, the rigor of
the tier rationale, the citation style, etc. Reload Obsidian to pick up changes.

## Adding a new command

1. Create `.claude/commands/<name>.md` with frontmatter (`description`, `argument-hint`) and instructions —
   describe the steps and which files/tools to use. (Optionally add a matching role in `.claude/agents/`.)
2. Reload Obsidian — `/<name>` appears in the slash menu.

That's the entire extension model: a new behavior is a new instruction file.

---

## Worked example: integrating STORM's multi-perspective discovery

[STORM](https://github.com/stanford-oval/storm) (Stanford OVAL) writes grounded articles by, first,
**discovering multiple *perspectives* on a topic and asking questions from each** (simulating writer↔expert
conversations), then building an outline and writing with citations. **Co-STORM** adds a human-steered
"roundtable" of LLM experts + a moderator, organized around a shared **mind map**.

Two of those ideas map cleanly onto Research OS:

### 1. Perspective-driven discovery → widen `/discover`
Today `/discover` searches by your keywords or snowballs from your `core` papers — which can inherit your
blind spots. STORM's fix: generate several *expert perspectives*, turn each into search questions, and search
from all of them. Add it as a command:

`.claude/commands/perspectives.md`
```markdown
---
description: STORM-style discovery — generate expert perspectives, then discover from each (widens coverage)
argument-hint: <topic>  |  (empty = use CLAUDE.md)
---
1. Read CLAUDE.md. For the topic ("$ARGUMENTS" or the dissertation topic), brainstorm 4–6 distinct
   **perspectives** an expert panel would bring (e.g. methods, evaluation, theory, applications, critics,
   adjacent fields). Show them to me to confirm/edit.  → gate
2. For each confirmed perspective, write 1–2 focused search questions.
3. Run the Scout (the /discover procedure) once per question via the Semantic Scholar tools; merge all hits,
   dedupe against 02 Literature Notes/ and across questions.
4. Present ONE combined, ranked shortlist tagged by which perspective surfaced each paper, saved to
   00 Inbox/. Then hand to /screen as usual.
Recommend only — I curate and add to Zotero.
```
Now `/perspectives "<topic>"` gives broader, less-biased coverage that flows straight into `/screen` →
`/sync-library` → `/analyze-paper`. Nothing else changes.

### 2. Co-STORM's roundtable + mind map → you already have the pieces
Co-STORM's "shared conceptual space" is exactly your **knowledge graph** (`07 Concepts/`), and its expert/
moderator roles map to your **agents**. A lightweight version: a `/roundtable` command that has 2–3 agent
personas (e.g. a methods expert, a skeptic/Critic, a synthesizer) ask and answer questions about your current
corpus — grounded in your notes — while **you steer**, and the takeaways are written into the graph and the
Synthesis note. It's the same human-gated, grounded pattern, just used for *interrogation* rather than drafting.

### What to keep
STORM/Co-STORM retrieve from the open web; Research OS deliberately grounds in **your curated, Zotero-backed
library** and cites `[@citekey]`. When you borrow their *questioning* ideas, keep our *grounding* — that's the
trade that protects you from hallucinated citations.

---

## Other systems worth borrowing from
- **PaperQA / RAG-over-PDFs** — stronger PDF retrieval for `/analyze-paper` and `/verify`.
- **Elicit / SciSpace** — structured extraction columns; mirror their fields in the literature-note template.
- **Connected Papers / ResearchRabbit** — citation-graph visuals; complements `/discover`'s snowballing.

Borrow the *technique*, keep the *principles*. Contributions welcome — see [../CONTRIBUTING.md](../CONTRIBUTING.md).
