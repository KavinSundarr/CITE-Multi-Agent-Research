#!/usr/bin/env python3
"""
Reconcile / audit: are Zotero and the vault holding the SAME papers?

Read-only. Compares your Zotero library (offline, via a DB copy) against the
literature notes in the vault, matching on the Zotero item key each note stores
in its `zotero:` frontmatter. Reports three buckets so you always know the state:

  IN BOTH        - matched (good)
  ZOTERO ONLY    - in Zotero, no vault note yet  -> import to the vault
  VAULT ONLY     - vault note with no Zotero item -> add to Zotero (e.g. /add-paper items)

Run anytime: `python scripts/reconcile_library.py`
"""
import re, shutil, sqlite3, tempfile
from pathlib import Path

from roconfig import VAULT, ZDIR, require_zotero
require_zotero()
LIT = VAULT / "02 Literature Notes"

# ---- Zotero side (offline DB copy) ----
tmp = Path(tempfile.mkdtemp())
for ext in ("", "-wal", "-shm"):
    s = ZDIR / f"zotero.sqlite{ext}"
    if s.exists():
        shutil.copy2(s, tmp / f"zotero.sqlite{ext}")
db = sqlite3.connect(f"file:{(tmp/'zotero.sqlite').as_posix()}?mode=ro", uri=True)
c = db.cursor()

# title (fieldID 1) per item; top-level real items only
zotero = {}  # key -> title
for key, title in c.execute("""
    SELECT i.key, COALESCE(idv.value,'(no title)')
    FROM items i
    JOIN itemTypes t ON t.itemTypeID = i.itemTypeID
    LEFT JOIN itemData id ON id.itemID = i.itemID AND id.fieldID =
        (SELECT fieldID FROM fields WHERE fieldName='title')
    LEFT JOIN itemDataValues idv ON idv.valueID = id.valueID
    WHERE t.typeName NOT IN ('attachment','note','annotation')
      AND i.itemID NOT IN (SELECT itemID FROM deletedItems)
"""):
    zotero[key] = title

# ---- Vault side ----
vault = {}   # zotero_key -> (citekey, title);  vault_only collects notes with no key
vault_only = []
for md in LIT.glob("*.md"):
    txt = md.read_text(encoding="utf-8")
    if "citekey:" not in txt:           # skip dashboards (Reading List, etc.)
        continue
    ck = md.stem
    title = (re.search(r'^title:\s*"?([^"\n]+)"?', txt, re.M) or [None, ck])[1]
    m = re.search(r'zotero://select/library/items/([A-Z0-9]+)', txt)
    if m:
        vault[m.group(1)] = (ck, title)
    else:
        vault_only.append((ck, title))

# ---- Compare ----
in_both = sorted(k for k in zotero if k in vault)
zotero_only = sorted(k for k in zotero if k not in vault)
vault_only_keys = sorted(k for k in vault if k not in zotero)

print(f"Zotero items: {len(zotero)}   |   Vault notes (with citekey): {len(vault)+len(vault_only)}\n")
print(f"IN BOTH: {len(in_both)}")
print(f"\nZOTERO ONLY (in Zotero, not yet a vault note) -> import to vault: {len(zotero_only)}")
for k in zotero_only:
    print(f"   - {zotero[k][:80]}   [{k}]")
print(f"\nVAULT ONLY (vault note, no matching Zotero item) -> add to Zotero: {len(vault_only)+len(vault_only_keys)}")
for ck, title in vault_only:
    print(f"   - {ck}   ({title[:70]})   [no zotero key]")
for k in vault_only_keys:
    print(f"   - {vault[k][0]}   ({vault[k][1][:60]})   [stale key {k}]")
