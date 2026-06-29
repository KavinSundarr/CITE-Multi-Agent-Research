# Architecture — how Research OS works

A team of single-responsibility AI agents that carry a literature review from *finding* papers to
*drafting* prose, coordinated by an orchestrator, with a **human gate at every consequential step**.

## The three context layers (the "shared brain")
1. **Obsidian notes + `[[links]]`** — the human-readable knowledge base (literature notes, MOCs, synthesis).
2. **Knowledge graph** (`07 Concepts/`) — entities (method / eval / gap / contribution) + typed edges; the
   machine-queryable / traversable layer (GraphRAG-lite).
3. **Operating memory** — `CLAUDE.md`, `workflow.md`, `Project Log`, `Session Context & Restore` (topic,
   procedure, running history). This is what lets a fresh session rebuild full context.

## The agents (each a gated stage)

| # | Stage | Agent | What it does | Command |
|---|-------|-------|--------------|---------|
| 1 | Plan / conduct | 🧭 Orchestrator | Surveys state, recommends next step, conducts the pipeline | `/research` |
| 2 | Search | 🔭 Scout | Finds papers (search / citation snowball / recommendations) | `/discover` |
| 3 | Screen | 🔍 Screener | Include / Maybe / Exclude vs scope | `/screen` |
| — | Collect | — | Zotero ⇄ vault parity (bidirectional, DOI-deduped) | `/sync-library` |
| 4 | Extract | 📝 Analyst | Reads the full PDF → method/strengths/applicability + tier | `/analyze-paper` |
| 5 | Map | 🗂️ Librarian | Wires entities into the knowledge graph | `/map-concepts` |
| 6 | Synthesize | 🧪 Synthesizer | Cross-paper taxonomy, gaps, contributions | (Synthesis note) |
| 7 | Write | ✍️ Scribe | Drafts cited sections, grounded only in the vault | `/draft` |
| QA | Verify | 🔎 Critic | Fact-checks notes vs PDFs and drafts vs sources | `/verify`, `/verify-draft` |

## How they work together
The agents **don't message each other** — they communicate through **shared state**: the vault notes, the
knowledge graph, and Zotero. One agent writes (the Analyst writes an analysis into a note); the next reads
it (the Librarian reads that analysis to extract concepts). This "blackboard" pattern keeps the system
accurate and lets each agent stay focused and within its context budget. The human orchestrates (or runs
`/research`) and approves at every gate.

## Non-negotiable rules
- **Human-in-the-loop everywhere** — agents recommend; the human decides.
- **Zotero is the single source of truth** — the vault mirrors it; never maintain two libraries.
- **Grounded & cited** — drafts cite every claim `[@citekey]`; the Critic flags anything a source doesn't back.
- **Local-first & private** — runs on your machine, your files, your AI key. Nothing is uploaded.

## Reuse for any field
Nothing is hard-wired to a topic. Point `CLAUDE.md` at a new area (title, research questions, scope) and run
`/research new` — the pipeline runs from an empty vault. The knowledge graph grows organically via `/map-concepts`.
