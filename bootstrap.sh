#!/usr/bin/env bash
# Research OS bootstrap (macOS / Linux) — installs the prerequisites, then sets up a vault.
# Usage:  bash bootstrap.sh
set -u
echo "=== Research OS bootstrap ==="
DIR="$(cd "$(dirname "$0")" && pwd)"
OS="$(uname -s)"

if [ "$OS" = "Darwin" ]; then
  if ! command -v brew >/dev/null 2>&1; then
    echo "Homebrew is required on macOS. Install it from https://brew.sh then re-run."; exit 1
  fi
  echo "Installing apps + tools via Homebrew…"
  brew install --cask obsidian zotero 2>/dev/null || true
  brew install python git uv 2>/dev/null || true
elif [ "$OS" = "Linux" ]; then
  echo "Linux: install Obsidian + Zotero from your distro (AppImage / Flatpak) — see PREREQUISITES.md."
  command -v uv  >/dev/null 2>&1 || curl -LsSf https://astral.sh/uv/install.sh | sh
  command -v git >/dev/null 2>&1 || echo "  (also install git, e.g.  sudo apt install git)"
fi

PY="$(command -v python3 || command -v python || true)"
if [ -n "${PY:-}" ]; then
  echo ""; echo "Scaffolding the vault (community plugins + Better BibTeX + MCP)…"
  "$PY" "$DIR/setup.py" --plugins --bbt
else
  echo "Python not found on PATH. Reopen your terminal, then run:  python3 setup.py --plugins --bbt"
fi

echo ""
echo "Done. Remaining manual steps: open the vault in Obsidian, turn on community plugins,"
echo "install the staged Better BibTeX .xpi in Zotero, fill in CLAUDE.md, and sign into Claude."
