"""Resolve the vault + Zotero paths for the Research OS scripts — no hardcoded paths.

VAULT : the Obsidian vault these scripts live inside (scripts/ sits at the vault root).
        Override with the RESEARCH_OS_VAULT environment variable.
ZDIR  : the Zotero data directory. Resolution order:
          1. RESEARCH_OS_ZOTERO env var
          2. <vault>/.research-os.json  ->  "zotero_dir"
          3. ~/Zotero  (Zotero's default on Windows, macOS, and Linux)

setup.py writes <vault>/.research-os.json if Zotero isn't at the default location.
"""
import json, os, sys
from pathlib import Path

VAULT = Path(os.environ.get("RESEARCH_OS_VAULT") or Path(__file__).resolve().parent.parent)


def _zotero_dir():
    env = os.environ.get("RESEARCH_OS_ZOTERO")
    if env:
        return Path(env)
    cfg = VAULT / ".research-os.json"
    if cfg.exists():
        try:
            d = json.loads(cfg.read_text(encoding="utf-8")).get("zotero_dir")
            if d:
                return Path(d)
        except Exception:
            pass
    return Path.home() / "Zotero"


ZDIR = _zotero_dir()


def require_zotero():
    """Exit with a clear message if the Zotero database isn't where we expect."""
    if not (ZDIR / "zotero.sqlite").exists():
        sys.exit(
            f"Zotero database not found at: {ZDIR / 'zotero.sqlite'}\n"
            f"Fix: set the RESEARCH_OS_ZOTERO env var, or add \"zotero_dir\" to "
            f"{VAULT / '.research-os.json'}."
        )
