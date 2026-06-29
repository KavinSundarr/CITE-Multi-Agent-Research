---
description: Keep Zotero and the vault holding the same papers — bidirectional, deduped by DOI
argument-hint: (optional) --dry-run to preview without writing
---

Reconcile the vault and Zotero so they hold the **same papers**. **Zotero should be open.**

1. To preview first, run: `python "${CLAUDE_PLUGIN_ROOT:-$PWD}/scripts/sync_library.py" --dry-run`  (writes nothing).
2. To apply, run: `python "${CLAUDE_PLUGIN_ROOT:-$PWD}/scripts/sync_library.py"`
   - **vault → Zotero:** a vault note not in Zotero is LINKED to an existing Zotero item (matched by DOI),
     or PUSHED into Zotero (connector) if it's genuinely new and has a DOI — never creating a duplicate.
   - **Zotero → vault:** a Zotero paper with no note gets a note + PDF created (exact Better BibTeX citekey);
     if a note already has that DOI it's linked instead of duplicated.
3. Report: linked / pushed / created / pdf-synced, and anything it couldn't reconcile.

Zotero is the source of truth; this keeps the vault identical to it (and vice-versa). Never overwrites notes.
Note: it cannot delete from Zotero (Zotero's local API is off) — duplicates in Zotero must be merged/deleted there.
