# The vault — what every folder is for, and how the workflow flows through it

Your whole project lives in one Obsidian vault: plain Markdown files in numbered folders. The numbers encode
the **flow of a paper** through your research, from raw capture to finished, cited prose. Here's each piece,
its job, and how the pipeline moves work between them.

## At a glance

```
CLAUDE.md            ← north star: your topic, research questions, scope (read by every AI session)
workflow.md          ← the operating procedure (how the pipeline works)
START HERE.md        ← the in-vault quick guide
Dashboard.md         ← live overview of the whole project

00 Inbox/            ← quick capture + where /discover drops shortlists
01 Papers/           ← the PDF files (one per paper, named by citekey)
02 Literature Notes/ ← one note per paper (the heart) + Reading List + Triage Board
03 Permanent Notes/  ← YOUR distilled ideas (your thinking, not a paper's)
04 MOCs/             ← hub notes: Home, the Synthesis, the Knowledge Graph dashboard
05 Dissertation/     ← chapter drafts (written by /draft)
06 Instructions/     ← memory + context: Project Log, Session Context, methodology
07 Concepts/         ← the knowledge graph (methods · evals · gaps · contributions)
99 Daily/            ← daily log
_templates/          ← note blueprints
```

## Folder by folder

### `CLAUDE.md` / `workflow.md` / `START HERE.md` (root)
- **CLAUDE.md** — the **north star**. It holds your title, research questions, **scope** (the Include/Exclude
  rules `/screen` uses), the tier definitions, and the working principles. Every AI session auto-reads it, so
  the agents always work *through your topic*. **Fill this in first.**
- **workflow.md** — the written procedure the pipeline follows.
- **START HERE.md** — a short orientation note for you inside the vault.

### `00 Inbox/`
**Purpose:** friction-free capture and a staging area. Drop any half-formed thought here; and `/discover`
saves its candidate shortlists here as `Discovery - <topic>.md`. You triage from here — nothing is lost.

### `01 Papers/`
**Purpose:** the actual **PDF files**, one per paper, named by citekey (`lewis2020rag.pdf`).
**How it's filled:** `/sync-library` copies them from Zotero. `/analyze-paper` reads them here for full-text
analysis. (Git-ignores PDFs by default; they sync to mobile if you use Syncthing.)

### `02 Literature Notes/` — the heart
**Purpose:** **one note per paper** (`<citekey>.md`). Each note's frontmatter carries the state the whole
system runs on:
- `status` — reading progress (to-read / reading / read)
- `tier` — importance (unranked / core / important / background / discarded)
- `theme`, `analyzed`, `pdf`, `doi`, `zotero` (the link back to the source-of-truth item)
The body holds the **Abstract**, then the **Method / Strengths / Applicability** sections `/analyze-paper`
fills, and a **Decision** block. This folder also holds two dashboards: **Reading List** (by status) and
**Paper Triage Board** (by tier).
**How it's filled:** `/sync-library` creates the notes; `/analyze-paper` writes the analysis + tier.

### `03 Permanent Notes/`
**Purpose:** **your own ideas**, distilled in your words and source-independent — the Zettelkasten layer. A
literature note says *what a paper claims*; a permanent note says *what you now think* (e.g. "Graph structure
helps LLMs respect hardware constraints"), and links to the papers that support it. This is where original
thinking accumulates. (You write these; the AI can help.)

### `04 MOCs/`
**Purpose:** **Maps of Content** — hub notes that tie a theme together. Key ones:
- **MOC - Home** — the top-level map.
- **Synthesis - Findings, Gaps & Contribution Directions** — the cross-paper synthesis (taxonomy + a
  gaps→contributions map). The Synthesizer step writes/updates this.
- **Knowledge Graph** — the Dataview dashboard over `07 Concepts/`.

### `05 Dissertation/`
**Purpose:** your **chapter drafts**. `/draft` writes cited sections here (lit-review, RQ answers, gaps,
outline), grounded only in your notes. `/verify-draft` checks them.

### `06 Instructions/`
**Purpose:** the **memory + context layer** that lets any future session pick up where you left off:
- **Project Log** — an append-only, dated record of what was done/decided (the agents append here).
- **Session Context & Restore** — a self-contained "how this project is set up" doc.
- **Methodology & Supervisor Notes** — durable guidance (supervisor feedback, methodology, deadlines, standing
  instructions for the AI).

### `07 Concepts/`
**Purpose:** the **knowledge graph** — one small note per *entity* (a method, an evaluation axis, a gap, a
contribution), each linking to the papers it appears in and the concepts it relates to. Those links are the
graph edges (visible in Obsidian's graph view, queryable via Dataview). It turns scattered findings into a
connected, traversable map — and the `gap → contribution` links are, structurally, your novelty argument.
**How it's filled:** `/map-concepts` extracts a paper's entities and wires them in (you confirm).

### `99 Daily/`
**Purpose:** a **daily log** — start each session here, jot your focus and rough notes, move things out later.

### `_templates/`
**Purpose:** the **blueprints** new notes are made from (Zotero Literature Note, Permanent Note, MOC, Daily
Note). The Zotero Integration plugin and `/sync-library` use the literature-note template so every paper note
has the same structure.

## The dashboards (live, Dataview-powered)
Open any of these in **Reading view** (`Ctrl+E`); they update themselves from your notes' frontmatter:
- **Dashboard** (root) — the single-screen overview: counts, analysis progress, the recommended next step,
  triage by tier, reading queue, knowledge-graph stats, and flags.
- **Paper Triage Board** (`02`) — papers grouped by `tier`.
- **Reading List** (`02`) — papers grouped by `status`.
- **Knowledge Graph** (`04`) — methods / evals / gaps / contributions, and gaps with no contribution yet.

## How a paper flows through the vault

```
CLAUDE.md (scope)
   │  /discover
   ▼
00 Inbox (shortlist)  ──/screen──▶  you add keepers to Zotero  ──/sync-library──▶  01 Papers (PDF) + 02 Literature Notes (note)
                                                                                          │  /analyze-paper (method + tier)
                                                                                          ▼
                                                                                    02 note (analyzed)
                                                                                          │  /map-concepts
                                                                                          ▼
                                                                                    07 Concepts (graph)  ──▶  04 Synthesis
                                                                                                                   │  /draft
                                                                                                                   ▼
                                                                                                             05 Dissertation  ──/verify-draft──▶  checked
```
Your own thinking lives alongside in **03 Permanent Notes**; the **Dashboard** shows the state of everything;
**06 Instructions** keeps the memory so any session can resume. `/research status` reads all of this and tells
you the single best next step.
