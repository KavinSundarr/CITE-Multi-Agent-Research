# Changelog

## v1.0.0
First public release — a local-first, human-gated agentic literature-review pipeline for Obsidian + Zotero.

- **Pipeline:** `/research` orchestrator + Scout (`/discover`), Screener (`/screen`), Analyst
  (`/analyze-paper`), Librarian (`/map-concepts`), Synthesizer, Scribe (`/draft`), Critic (`/verify`,
  `/verify-draft`) — 9 commands, 6 agents.
- **Zotero as single source of truth** with bidirectional, DOI-deduped sync (`/sync-library`).
- **Knowledge graph** (`07 Concepts/`) + live **Dashboard** (Dataview).
- **Context-retention layer** — `CLAUDE.md`, `workflow.md`, `Project Log`, `Session Context & Restore`.
- **Two install channels** — repo (`setup.py`) and Claude Code plugin (`/plugin install`).
- **Bootstrap installers** (`bootstrap.ps1` / `bootstrap.sh`) — install prerequisites, auto-install the
  Obsidian community plugins, stage Better BibTeX, and scaffold the vault.
- Semantic Scholar discovery via MCP (`uv`-run, no path setup in the plugin channel).
