# Research OS

> **The cite-grounded, human-in-the-loop research assistant I built for my dissertation — now open-source.**

Research OS turns an [Obsidian](https://obsidian.md) vault + [Zotero](https://www.zotero.org) into a
literature-review pipeline run by specialist AI agents (via [Claudian](https://github.com/YishenTu/claudian)).
Its one defining idea: **every drafted sentence is grounded only in your own notes and cites its source
`[@citekey]`, and a separate Critic agent fact-checks it** — so AI helps you write *without inventing claims*.

**Who it's for:** MSc/PhD (and beyond) researchers who use Obsidian + Zotero and want AI help with
discovery, synthesis, and *grounded* drafting — while keeping control of every decision.

## What this is — and isn't

- ✅ A **human-gated** assistant — every agent *recommends*; you confirm. It finds, screens, reads, maps,
  drafts (cited), and fact-checks, but you make every call.
- ✅ Your **Obsidian vault and Zotero library stay on your machine**; you use your own Claude key.
- ⚠️ **Not** a "write my thesis" button — `/draft` produces *cited first drafts from your own notes* for you
  to rewrite and verify, not finished or submittable text.
- ⚠️ **Not** fully offline — the AI calls (Claude) and paper search (Semantic Scholar) send text to those
  services under your keys. Nothing is uploaded to any server *we* run.

## Academic integrity

AI-assisted writing is governed by **your institution's policy** — check it before using `/draft` on any
assessed work, and disclose AI assistance where required. Research OS is designed to keep you honest
(grounded + cited + a fact-checking Critic), but **you are the author and remain responsible for every claim.**

## What it does

The full literature-review loop, run as specialist agents that hand off through your vault:

```
find → screen → collect → analyze → map → synthesize → draft → verify
```

| Command | Agent | What it does |
|---------|-------|--------------|
| `/research` | 🧭 Orchestrator | Surveys state + recommends the next step; conducts the whole pipeline (status / continue / new) |
| `/discover` | 🔭 Scout | Finds papers via Semantic Scholar (search / citation snowball / recommendations) |
| `/screen` | 🔍 Screener | Labels a shortlist Include / Maybe / Exclude against your scope |
| `/sync-library` | — | Keeps Zotero ⇄ vault holding the same papers (bidirectional, DOI-deduped) |
| `/analyze-paper` | 📝 Analyst | Reads the full PDF → method / strengths / applicability + a recommended tier |
| `/map-concepts` | 🗂️ Librarian | Wires a paper's methods / gaps / contributions into a knowledge graph |
| `/draft` | ✍️ Scribe | Drafts cited sections, grounded only in your notes |
| `/verify` · `/verify-draft` | 🔎 Critic | Fact-checks notes against PDFs and drafts against their sources |

Plus a live **Dashboard** (Dataview). Full reference: **[docs/commands.md](docs/commands.md)**.

## How it works — the pipeline

You do a literature review the normal way, but each step is an AI specialist you trigger and approve:

1. **Find** — `/discover <topic>` searches Semantic Scholar (or snowballs from your `core` papers) and saves a shortlist to `00 Inbox/`.
2. **Screen** — `/screen` labels each candidate **Include / Maybe / Exclude** against the scope in your `CLAUDE.md`.
3. **Collect** — you add the keepers to **Zotero** (Add by Identifier / browser connector); `/sync-library` mirrors them into the vault as notes + PDFs (Zotero stays the single source of truth).
4. **Analyze** — `/analyze-paper <citekey>` reads the *full PDF*, writes method/strengths/applicability into the note, and recommends an importance **tier** (you confirm).
5. **Map** — `/map-concepts <citekey>` extracts the paper's methods/gaps/contributions into an in-vault **knowledge graph** (`07 Concepts/`).
6. **Synthesize** — once a cluster is analyzed, a Synthesis note builds a cross-paper taxonomy + a gaps→contributions map.
7. **Draft** — `/draft outline` / `/draft <section>` writes **cited** prose into `05 Dissertation/`, **only** from your notes.
8. **Verify** — `/verify` and `/verify-draft` independently fact-check notes against PDFs and drafts against their sources.

`/research status` tells you where you are and what to do next; `/research continue` (or `new`) conducts the whole loop, pausing at every gate. The agents never message each other — they **communicate through shared state** (your notes + the knowledge graph + Zotero), which is what keeps the system accurate. See **[docs/architecture.md](docs/architecture.md)**.

## The vault — where everything lives

Your whole project is plain Markdown in one Obsidian vault. The numbered folders encode a paper's journey
from raw capture to cited prose (full guide: **[docs/vault.md](docs/vault.md)**):

| Folder | Role | Filled by |
|--------|------|-----------|
| `CLAUDE.md` (root) | **North star** — topic, research questions, scope (read by every AI session). *Fill first.* | you |
| `00 Inbox/` | Quick capture + where `/discover` drops shortlists | you · Scout |
| `01 Papers/` | The **PDF files** (one per paper, named by citekey) | `/sync-library` |
| `02 Literature Notes/` | **One note per paper** — `status`/`tier` + Method/Strengths/Applicability; also Reading List + Triage Board | `/sync-library` · `/analyze-paper` |
| `03 Permanent Notes/` | **Your own ideas**, in your words (not a paper's) | you |
| `04 MOCs/` | Hub notes: MOC Home, the **Synthesis**, the Knowledge Graph dashboard | Synthesizer |
| `05 Dissertation/` | Your **chapter drafts** | `/draft` |
| `06 Instructions/` | **Memory** — Project Log, Session Context & Restore, methodology notes | agents · you |
| `07 Concepts/` | The **knowledge graph** (methods · evals · gaps · contributions) | `/map-concepts` |
| `99 Daily/` | Daily log | you |
| `_templates/` | Note blueprints | — |

**Dashboards** (open in Reading view): **Dashboard** (overview + next step), **Paper Triage Board** (by tier),
**Reading List** (by status), **Knowledge Graph** (concepts + open gaps).

**How a paper flows:**
```
CLAUDE.md → /discover → 00 Inbox → /screen → add to Zotero → /sync-library → 01 Papers + 02 Literature Notes
→ /analyze-paper → /map-concepts → 07 Concepts → 04 Synthesis → /draft → 05 Dissertation → /verify-draft
```
Your thinking lives in `03`, memory in `06`, and the Dashboard shows the state of everything.

## Install

Two ways (full step-by-step, both methods: **[docs/installation.md](docs/installation.md)**):

**A — Bootstrap (installs the prerequisites for you):**
```bash
git clone https://github.com/KavinSundarr/research-os
cd research-os
# Windows:
powershell -ExecutionPolicy Bypass -File bootstrap.ps1
# macOS / Linux:
bash bootstrap.sh
```

**B — Independent (you already have, or want to install, the tools yourself):**
```bash
python setup.py            # interactive; or --new <path> / --vault <path>
```

**Terminal Claude Code user?** Install the AI commands as a plugin instead — **[docs/plugin.md](docs/plugin.md)**.

See **[PREREQUISITES.md](PREREQUISITES.md)** for the tools you'll need.

## The tools it builds on

Research OS orchestrates tools you run yourself — each has a specific role. How to set up and use each one
for this workflow is in **[docs/tools.md](docs/tools.md)**.

| Tool | Role here |
|------|-----------|
| [Obsidian](https://obsidian.md) + [Claudian](https://github.com/YishenTu/claudian) | the vault, and Claude *inside* it (runs the commands) |
| [Zotero](https://www.zotero.org) + [Better BibTeX](https://retorque.re/zotero-better-bibtex/) + [Connector](https://www.zotero.org/download/connectors) | the reference library (source of truth), stable citekeys, and one-click saving from the browser |
| [Zotero Integration](https://github.com/obsidian-community/obsidian-zotero-integration) | imports papers from Zotero into vault notes |
| [Dataview](https://github.com/blacksmithgu/obsidian-dataview) | powers the live dashboards |
| [Semantic Scholar](https://www.semanticscholar.org/product/api) (MCP) | the discovery backend for `/discover` |

## Extend it — and try your own methods

Everything is **plain Markdown** (`.claude/commands`, `.claude/agents`) and small Python scripts — so you can
edit any agent, change the tier scheme or screening criteria, add a new `/draft` section type, or write a whole
new command. You can also fold in techniques from other research systems — e.g. Stanford's
[STORM](https://github.com/stanford-oval/storm) multi-perspective question-asking to widen `/discover`'s
coverage. A worked walkthrough is in **[docs/extending.md](docs/extending.md)**.

## Principles

- **Human-in-the-loop everywhere.** Every agent *recommends*; you confirm. Nothing consequential happens without you.
- **Zotero is the single source of truth.** The vault mirrors it — no two-library drift.
- **Grounded, cited, honest.** Drafts cite every claim (`[@citekey]`); the Critic flags anything a source doesn't back.
- **Local-first.** Your Obsidian vault and Zotero library stay on your machine, under your own AI key. (Paper
  search and the AI calls themselves use external APIs — see "What this is — and isn't".)
- **Reusable for any field.** Point `CLAUDE.md` at a new topic and run `/research new`.

## Documentation

- **[installation.md](docs/installation.md)** — both install methods, step by step
- **[commands.md](docs/commands.md)** — every command, args, examples
- **[tools.md](docs/tools.md)** — each tool's role + how to use it here
- **[vault.md](docs/vault.md)** — the vault's folders (00–07, 99) + dashboards, and how the workflow flows through them
- **[architecture.md](docs/architecture.md)** — how the multi-agent system works
- **[extending.md](docs/extending.md)** — customize it + integrate methods like STORM
- **[plugin.md](docs/plugin.md)** — the Claude Code plugin channel

## Repository layout

```
research-os/
  .claude/          commands + agents (the AI pipeline)
  vault-template/   folders, note templates, CLAUDE.md template, dashboards, context-retention files
  scripts/          path-free Python helpers (sync, reconcile, config)
  setup.py          installer · bootstrap.ps1 / bootstrap.sh  prerequisite installers
  .claude-plugin/   plugin + marketplace manifests
  docs/             installation, commands, tools, architecture, extending, plugin
```

## License

MIT — see [LICENSE](LICENSE). Built on and grateful to the projects listed above.
