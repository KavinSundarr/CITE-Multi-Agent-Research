# The tools — roles and how to use them

Research OS is a thin layer over six tools. Here's exactly what each one does **in this workflow** and how
you use it. None of them are optional — together they are the system.

---

## Obsidian — the vault
**Role:** your knowledge base. Every note, the knowledge graph, the dashboards, and your drafts are plain
Markdown files in an Obsidian *vault* (a folder).
**How you use it:** open the vault Research OS scaffolded. Read/edit notes, follow `[[links]]`, use the
graph view, and run the AI commands through Claudian. Toggle **Reading view** (`Ctrl+E`) to see the
Dataview dashboards render.

## Claudian — Claude inside Obsidian
**Role:** the engine. Claudian embeds Claude in an Obsidian sidebar, with your vault as its working
directory, so the `/research`, `/discover`, `/analyze-paper`, `/draft`, … commands actually run.
**How you use it:**
- Open the Claudian sidebar (its ribbon icon, or command palette → "Claudian").
- Type a command (e.g. `/research status`) and chat. Claudian reads your `CLAUDE.md`, the commands in
  `.claude/commands`, and the agents in `.claude/agents` automatically.
- Pick a **model** (Sonnet is a good default; Opus for hard synthesis) and watch your usage — big PDFs cost tokens.
- It persists conversations, so you can resume a session.

## Zotero — the reference library (single source of truth)
**Role:** the authoritative list of your papers + their PDFs + bibliographic metadata. Research OS treats
Zotero as the source of truth and mirrors it into the vault — so you never maintain two libraries.
**How you use it:**
- **Add papers** two ways: the **browser connector** (one click on a paper's page — works for paywalled
  papers when you're logged into your institution), or **Add by Identifier** (the magic-wand button → paste
  an arXiv id / DOI — great for the ids `/discover` hands you).
- Read + highlight PDFs in Zotero; those highlights flow into your notes on import.
- Never add a paper "only to the vault" — always to Zotero, then `/sync-library`.

## Zotero Connector — save papers from the browser
**Role:** the browser extension that adds a paper (its PDF + metadata) to Zotero **in one click** from a
journal page, arXiv, Google Scholar, or PubMed. It's the easiest way to feed your library — and the way to
capture **paywalled** papers (it uses your logged-in institutional access).
**How you use it:**
- Install it once from [zotero.org/download/connectors](https://www.zotero.org/download/connectors)
  (Chrome / Firefox / Edge / Safari) and pin the icon to your toolbar.
- With Zotero **open**, browse to a paper and click the connector icon — it saves the item (and PDF where
  available) into your library. Then run `/sync-library` to mirror it into the vault.
- It pairs with `/discover`: the Scout hands you arXiv ids / DOIs — open them and click the connector (or
  paste the id into Zotero's **Add by Identifier**).

## Better BibTeX — citekeys + the sync's data link
**Role:** gives every paper a stable **citation key** (e.g. `lewis2020rag`) used to name notes
(`02 Literature Notes/<citekey>.md`) and to cite in drafts (`[@citekey]`). It also exposes the local
JSON-RPC connection that `/sync-library` reads to get citekeys + metadata.
**How you use it:** mostly invisible. After installing it, each Zotero item shows a **Citation Key** in the
right panel. Keep the default key format unless you have a reason to change it. Zotero must be **open** for
`/sync-library` to work.

## Zotero Integration — importing papers into the vault
**Role:** the Obsidian plugin that turns a Zotero item into a templated literature note (title, authors,
abstract, your highlights) — the manual import path.
**How you use it:** one-time setup — Settings → Zotero Integration → **Import Formats → Add**:
- **Name:** `Literature Note`
- **Output Path:** `02 Literature Notes/{{citekey}}`
- **Template File:** `_templates/Zotero Literature Note.md`
Then: command palette → "Zotero Integration: Literature Note" → pick a paper → a note appears.
*(For bulk mirroring, `/sync-library` creates notes for everything in Zotero in one go — use the plugin when
you want a single rich import with annotations.)*

## Dataview — the dashboards
**Role:** turns the `status` / `tier` / `analyzed` frontmatter and the `07 Concepts/` graph into **live
tables** — the `Dashboard`, `Paper Triage Board`, `Reading List`, and `Knowledge Graph` notes.
**How you use it:** enable **Settings → Dataview → "Enable JavaScript Queries"** (the cards need it), then
open any dashboard in **Reading view**. You never write queries — the dashboards update themselves from your
notes' frontmatter.

## Semantic Scholar (MCP) — the discovery backend
**Role:** the academic search engine behind `/discover` — keyword search, citation snowballing, and paper
recommendations across ~200M papers. It's wired in as an MCP server (installed by `setup.py`).
**How you use it:** indirectly, via `/discover`. It works without an API key (rate-limited); for heavier use
get a free [S2 API key](https://www.semanticscholar.org/product/api) and add it to the MCP config.

---

## How they fit together
```
You + Claudian (Obsidian)  ── run commands ──▶  the vault (notes + 07 Concepts graph)
        │                                                  ▲
        │  /discover                                       │  /sync-library mirrors
        ▼                                                  │
  Semantic Scholar  ──suggests──▶  you add to ──▶  Zotero (+ Better BibTeX) = source of truth
```
Obsidian/Claudian is where you work; Zotero is the authoritative library; Dataview shows the state; Semantic
Scholar feeds discovery. See [architecture.md](architecture.md) for the agent design.
