# Installing as a Claude Code plugin

The plugin packages the **AI side** of Research OS — the slash commands, the agents, and the Semantic
Scholar MCP server — for **terminal Claude Code**. Install it in one line; no clone, no `setup.py`.

```
/plugin marketplace add KavinSundarr/research-os
/plugin install research-os@research-os
```

That gives you `/research`, `/discover`, `/screen`, `/sync-library`, `/analyze-paper`, `/map-concepts`,
`/draft`, `/verify`, `/verify-draft`, the six agents, and the `semantic-scholar` MCP (run via `uv run`,
so no path setup — `uv` just needs to be installed).

## Which channel should I use?

| You run Claude in… | Use |
|--------------------|-----|
| **Obsidian (Claudian)** — the main way | the **repo install** (`python setup.py`). Claudian reads the *vault's* `.claude/` folder, not Claude Code plugins. |
| **A terminal** (Claude Code) opened in your vault | either — the **plugin** is the quick path; the repo install also works |

## Notes

- **Working directory must be your vault.** The commands and scripts resolve the vault from the current
  directory (or the `RESEARCH_OS_VAULT` env var). Run Claude Code from inside your Obsidian vault folder.
- **Vault structure.** The plugin ships the commands/agents/MCP, not the Obsidian folder layout. If you're
  starting a fresh vault, run `python setup.py` once (or copy `vault-template/`) to get the folders,
  templates, dashboards, and `CLAUDE.md`.
- **`/sync-library`** uses the bundled scripts via `${CLAUDE_PLUGIN_ROOT}`; `uv` and an open Zotero (with
  Better BibTeX) are required, same as the repo install.
- **Updating:** `/plugin update research-os`.
