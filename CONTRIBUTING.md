# Contributing to Research OS

Thanks for your interest! Research OS is a local-first, human-in-the-loop research assistant. Contributions
that keep it **simple, transparent, and human-gated** are very welcome.

## Ways to help
- **Bugs / ideas** — open an issue. Include your OS, what you ran, and what happened.
- **New agents / commands** — add a `.claude/commands/<name>.md` and (if it's a role) a `.claude/agents/<name>.md`.
- **Better domain defaults** — e.g. screening criteria for a field, or a new `/draft` section type.
- **Docs** — clarity fixes are great first PRs.

## Project layout
```
.claude/          commands + agents (the pipeline)
vault-template/   the Obsidian vault scaffold (folders, templates, dashboards, CLAUDE.md)
scripts/          roconfig + sync_library + reconcile_library (Python, no hardcoded paths)
setup.py          installer · bootstrap.ps1 / bootstrap.sh  prerequisite installers
.claude-plugin/   plugin + marketplace manifests (the Claude Code plugin channel)
docs/             architecture, commands, plugin guides
```

## Principles to preserve (please don't break these)
- **Human-in-the-loop everywhere** — agents recommend; the human decides. No silent writes to tiers or Zotero.
- **Grounded & cited** — drafting/verification work only from vault content; cite every claim.
- **Zotero is the single source of truth** — the vault mirrors it.
- **No hardcoded paths** — anything machine-specific goes through `scripts/roconfig.py` or `setup.py`.
- **Local-first & private** — never add anything that uploads the user's notes, papers, or keys.

## Pull requests
- Keep changes focused; one feature/fix per PR.
- Test `python setup.py --new /tmp/test-vault --no-mcp` and `python -m py_compile scripts/*.py` before submitting.
- Update `docs/commands.md` and `CHANGELOG.md` if you add or change a command.

By contributing you agree your work is licensed under the project's [MIT License](LICENSE).
