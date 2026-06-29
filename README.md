# Research OS

An open-source, **local-first agentic research assistant** that turns an [Obsidian](https://obsidian.md)
vault into a literature-review pipeline run by a team of specialist AI agents — coordinated, **human-gated**,
and built on tools you already own. Your papers, notes, and AI keys never leave your machine.

> Built on top of [Claudian](https://github.com/YishenTu/claudian) (Claude inside Obsidian),
> [Zotero](https://www.zotero.org) + [Better BibTeX](https://retorque.re/zotero-better-bibtex/),
> [Dataview](https://github.com/blacksmithgu/obsidian-dataview), and the
> [Semantic Scholar](https://www.semanticscholar.org/product/api) API.

## What it does

It runs the full literature-review loop as specialist agents that hand off through your vault:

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
| `/draft` | ✍️ Scribe | Drafts cited dissertation sections, grounded only in your notes |
| `/verify` · `/verify-draft` | 🔎 Critic | Fact-checks notes against PDFs and drafts against their sources |

Plus a live **Dashboard** (Dataview) over the whole project.

## Principles

- **Human-in-the-loop everywhere.** Every agent *recommends*; you confirm. Nothing consequential happens without you.
- **Zotero is the single source of truth.** The vault mirrors it — no two-library drift.
- **Grounded, cited, honest.** Drafts cite every claim (`[@citekey]`); the Critic flags anything a source doesn't back.
- **Local-first & private.** Runs on your machine, your files, your Claude key. Nothing is uploaded.
- **Reusable for any field.** Point `CLAUDE.md` at a new topic and run `/research new`.

## Install

```bash
git clone https://github.com/<you>/research-os
cd research-os
python setup.py   # detects your Obsidian + Zotero, installs the MCP server, scaffolds a vault
```

Or install the AI commands as a Claude Code plugin (see `docs/plugin.md`).

See [PREREQUISITES.md](PREREQUISITES.md) for the (mostly free) tools you'll need first.

## How it works

Each agent is a single-responsibility specialist. They don't message each other — they **communicate
through shared state**: the vault notes, a knowledge graph (`07 Concepts/`), and Zotero. The human
orchestrates (or runs `/research` to conduct it), approving at every gate. This "blackboard" design is
what keeps the system accurate and lets it scale.

## Repository layout

```
research-os/
  .claude/          commands + agents (the AI pipeline)
  vault-template/   folders, note templates, CLAUDE.md template, dashboards
  scripts/          path-parameterized Python helpers (sync, reconcile)
  setup.py          one-command installer
  docs/             command reference, plugin guide, philosophy
```

## License

MIT — see [LICENSE](LICENSE). Built on and grateful to the projects listed above.
