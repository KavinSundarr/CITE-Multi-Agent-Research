# Prerequisites

Research OS orchestrates tools you run yourself. You'll need these installed first — all free except a
Claude plan. It's "bring your own tools + AI key": nothing is hosted, nothing leaves your machine.

> **Tip:** `bootstrap.ps1` (Windows) / `bootstrap.sh` (macOS/Linux) install most of this automatically via
> your OS package manager and auto-install the Obsidian plugins + stage Better BibTeX. This list is for
> manual setup and reference.

## Required

| Tool | Why | Notes |
|------|-----|-------|
| [Obsidian](https://obsidian.md) | The vault (your knowledge base) | Free. Desktop. |
| [Claudian](https://github.com/YishenTu/claudian) | Claude **inside** Obsidian — runs the commands/agents | Community plugin. Desktop-only. |
| A Claude plan or API key | Powers the agents | Claude Pro/Max subscription or an Anthropic API key |
| [Zotero](https://www.zotero.org) 7+ | Reference manager — the single source of truth | Free |
| [Better BibTeX](https://retorque.re/zotero-better-bibtex/) | Stable citation keys + the JSON-RPC the sync uses | Zotero add-on |
| [Zotero Integration](https://github.com/obsidian-community/obsidian-zotero-integration) | Imports papers into the vault | Obsidian community plugin |
| [Zotero Connector](https://www.zotero.org/download/connectors) | Browser extension — saves a paper (+ PDF + metadata) from any journal/arXiv/Scholar page to Zotero in one click | Chrome / Firefox / Edge / Safari |
| [Dataview](https://github.com/blacksmithgu/obsidian-dataview) | Powers the dashboards (enable JS queries) | Obsidian community plugin |
| [Python](https://www.python.org) 3.10+ | The sync/helper scripts | |
| [uv](https://docs.astral.sh/uv/) | Installs/runs the Semantic Scholar MCP server | |
| [git](https://git-scm.com) | Install + version history (restore points) | |

## Optional

| Tool | Why |
|------|-----|
| A free [Semantic Scholar API key](https://www.semanticscholar.org/product/api) | Higher discovery rate limits (works without it) |
| [Syncthing](https://syncthing.net) | Sync the vault to mobile |

## Platform notes

Developed and tested on Windows. The scripts are cross-platform Python; `setup.py` auto-detects paths
(Obsidian config, Zotero data dir). The Semantic Scholar MCP install via `uv tool install` works on all
platforms. Paths and the MCP launch command are written into a local config — nothing is hardcoded.
