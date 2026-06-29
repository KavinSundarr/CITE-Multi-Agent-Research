# Installation

Research OS runs on tools you install on your own machine. There are **two ways** to install — pick one.
Both end the same way: an Obsidian vault with the pipeline ready, and a few GUI steps only you can do.

> First read [PREREQUISITES.md](../PREREQUISITES.md) so you know what's being installed and why.

---

## Method A — Bootstrap (installs the prerequisites for you)

Best if you don't already have the tools. One command installs the apps + CLI tools, auto-installs the
Obsidian plugins, stages Better BibTeX, installs the MCP server, and scaffolds a vault.

```bash
git clone https://github.com/KavinSundarr/research-os
cd research-os
```
**Windows:**
```powershell
powershell -ExecutionPolicy Bypass -File bootstrap.ps1
```
**macOS / Linux:**
```bash
bash bootstrap.sh
```

What it installs via your package manager: Obsidian, Zotero, Python, git, uv. Then it runs
`setup.py --plugins --bbt`. *(On Windows, if Python was just installed and isn't on PATH yet, close and
reopen the terminal, then run `python setup.py --plugins --bbt`.)*
*(On Linux, Obsidian/Zotero are AppImage/Flatpak — install those from your distro; the script handles the rest.)*

→ Now do the **[Final GUI steps](#final-gui-steps-both-methods)** below.

---

## Method B — Independent (install the tools yourself)

Best if you already have some tools, are on Linux, or want full control. Install each prerequisite, then
scaffold the vault.

**1. Install the prerequisites** (see [PREREQUISITES.md](../PREREQUISITES.md) for links):
Obsidian, Zotero, Python 3.10+, [uv](https://docs.astral.sh/uv/), git, and a Claude plan or API key.

**2. Scaffold the vault:**
```bash
git clone https://github.com/KavinSundarr/research-os
cd research-os
python setup.py            # interactive: pick an existing vault or create a new one
# non-interactive: python setup.py --new "/path/to/vault"   (or --vault "/existing/vault")
# add --plugins to auto-install the Obsidian plugins, --bbt to stage Better BibTeX
```
`setup.py` copies the vault template + commands/agents + scripts in, installs the Semantic Scholar MCP
server (`uv tool install`), writes `.claude/mcp.json`, and detects your Zotero data directory.

**3. Install the Obsidian plugins** (if you didn't pass `--plugins`): in Obsidian, Settings → Community
plugins → Browse → install **Claudian**, **Zotero Integration**, **Dataview**.

**4. Install Better BibTeX** (if you didn't pass `--bbt`): download the `.xpi` from
[Better BibTeX releases](https://github.com/retorquere/zotero-better-bibtex/releases) and install it in
Zotero (step in the GUI section below).

→ Now do the **Final GUI steps** below.

---

## Final GUI steps (both methods)

These can't be scripted — they need the apps' UIs:

1. **Open the vault in Obsidian** — "Open folder as vault", pick the vault `setup.py` created.
2. **Turn on community plugins** — Settings → Community plugins → turn off Restricted mode if prompted, and
   confirm Claudian, Zotero Integration, and Dataview are enabled. **Restart Obsidian.**
3. **Enable Dataview JS queries** — Settings → Dataview → turn ON "Enable JavaScript Queries" (for the dashboards).
4. **Install Better BibTeX in Zotero** — Zotero → Tools → Plugins → gear icon → Install Plugin From File →
   pick the `.xpi` (it's in your vault if you used `--bbt`). Restart Zotero; accept the default citekey format.
5. **Set up Zotero Integration** — in Obsidian, Settings → Zotero Integration → add an Import Format:
   Output Path `02 Literature Notes/{{citekey}}.md`, Template `_templates/Zotero Literature Note.md`.
   (Details in [tools.md](tools.md).)
6. **Install the Zotero Connector** in your browser from
   [zotero.org/download/connectors](https://www.zotero.org/download/connectors) and pin it — one-click saving
   of papers to Zotero (including paywalled ones, via your institutional login).
7. **Sign into Claude in Claudian** — open the Claudian sidebar and authenticate (your Claude plan / API key).
8. **Fill in `CLAUDE.md`** — open it and replace the placeholders with your topic, research questions, and scope.

## Verify it works

In Claudian, run:
```
/research status
```
On a fresh vault it should report an empty library and suggest `/research new`. That confirms the pipeline,
the agents, and the MCP are wired up. From here, follow [commands.md](commands.md).

## Troubleshooting

- **A command isn't in the slash menu** → reload Obsidian (commands load at startup).
- **Dashboards show code, not tables** → enable Dataview's JavaScript Queries, then open in Reading view (`Ctrl+E`).
- **`/discover` says no MCP tool** → it falls back to the Semantic Scholar public API automatically; that's fine.
  For higher rate limits, add a free [S2 API key](https://www.semanticscholar.org/product/api).
- **`/sync-library` errors** → Zotero must be open (it uses Better BibTeX's local connection). If your Zotero
  data dir isn't `~/Zotero`, set `RESEARCH_OS_ZOTERO` or add `zotero_dir` to `<vault>/.research-os.json`.
