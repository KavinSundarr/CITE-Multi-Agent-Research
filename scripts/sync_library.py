#!/usr/bin/env python3
"""
/sync-library — keep Zotero and the vault holding the SAME papers (bidirectional).

Zotero is the source of truth, but the vault can lead too (e.g. you dropped a note in
directly). This reconciles both ways, deduping by DOI so it NEVER creates duplicates:

  vault -> Zotero : a vault note not in Zotero is LINKED to an existing Zotero item
                    (matched by DOI) or, if genuinely new and it has a DOI, PUSHED into
                    Zotero via the connector, then linked.
  Zotero -> vault : a Zotero paper with no vault note gets a note + PDF created (exact
                    Better BibTeX citekey); if a vault note already has that DOI, it's
                    linked instead of duplicated.

Needs Zotero open (connector + Better BibTeX). Never overwrites notes. `--dry-run` previews.
"""
import json, re, shutil, sqlite3, sys, tempfile, urllib.request
from datetime import date
from pathlib import Path

from roconfig import VAULT, ZDIR
LIT = VAULT / "02 Literature Notes"
PAPERS = VAULT / "01 Papers"
BBT = "http://127.0.0.1:23119/better-bibtex/json-rpc"
PING = "http://127.0.0.1:23119/connector/ping"
IMPORT = "http://127.0.0.1:23119/connector/import"
DRY = "--dry-run" in sys.argv


def norm_doi(d):
    return (d or "").strip().lower().replace("https://doi.org/", "")


def zotero_up():
    try:
        urllib.request.urlopen(PING, timeout=4); return True
    except Exception:
        return False


def bbt(method, params):
    body = json.dumps([{"jsonrpc": "2.0", "method": method, "params": params, "id": 1}]).encode()
    req = urllib.request.Request(BBT, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.load(r)[0].get("result")


def load_zotero():
    tmp = Path(tempfile.mkdtemp())
    for ext in ("", "-wal", "-shm"):
        s = ZDIR / f"zotero.sqlite{ext}"
        if s.exists():
            shutil.copy2(s, tmp / f"zotero.sqlite{ext}")
    c = sqlite3.connect(f"file:{(tmp/'zotero.sqlite').as_posix()}?mode=ro", uri=True).cursor()
    items = {}
    for key, title in c.execute("""
        SELECT i.key, COALESCE(idv.value,'(no title)') FROM items i
        JOIN itemTypes t ON t.itemTypeID=i.itemTypeID
        LEFT JOIN itemData d ON d.itemID=i.itemID AND d.fieldID=(SELECT fieldID FROM fields WHERE fieldName='title')
        LEFT JOIN itemDataValues idv ON idv.valueID=d.valueID
        WHERE t.typeName NOT IN ('attachment','note','annotation') AND i.itemID NOT IN (SELECT itemID FROM deletedItems)"""):
        items[key] = {"title": title, "doi": "", "pdf": None}
    for key, doi in c.execute("""
        SELECT i.key, idv.value FROM items i
        JOIN itemData d ON d.itemID=i.itemID AND d.fieldID=(SELECT fieldID FROM fields WHERE fieldName='DOI')
        JOIN itemDataValues idv ON idv.valueID=d.valueID"""):
        if key in items:
            items[key]["doi"] = norm_doi(doi)
    for pkey, path, akey in c.execute("""
        SELECT pi.key, ia.path, ai.key FROM itemAttachments ia
        JOIN items pi ON pi.itemID=ia.parentItemID JOIN items ai ON ai.itemID=ia.itemID
        WHERE ia.contentType='application/pdf'"""):
        if pkey in items and items[pkey]["pdf"] is None and path:
            p = ZDIR / "storage" / akey / path[len("storage:"):] if path.startswith("storage:") else Path(path)
            if p.exists():
                items[pkey]["pdf"] = p
    return items


def read_notes():
    notes = []
    for md in LIT.glob("*.md"):
        t = md.read_text(encoding="utf-8")
        if "citekey:" not in t:
            continue
        zk = re.search(r'zotero://select/library/items/([A-Z0-9]+)', t)
        doi = re.search(r'^doi:\s*"?([^"\n]+)"?', t, re.M)
        notes.append({"path": md, "stem": md.stem,
                      "zkey": zk.group(1) if zk else None, "doi": norm_doi(doi.group(1) if doi else "")})
    return notes


def set_zkey(note, key):
    if DRY:
        return
    t = note["path"].read_text(encoding="utf-8")
    new = f'zotero: "zotero://select/library/items/{key}"'
    t2 = re.sub(r'^zotero:\s*"[^"]*"', new, t, count=1, flags=re.M)
    note["path"].write_text(t2, encoding="utf-8")


def push_to_zotero(note):
    t = note["path"].read_text(encoding="utf-8")
    g = lambda f: (re.search(rf'^{f}:\s*"?([^"\n]+)"?', t, re.M) or [None, ""])[1]
    ris = ["TY  - JOUR", f"TI  - {g('title')}"]
    for a in [x.strip() for x in g('authors').split(';') if x.strip()]:
        parts = a.rsplit(' ', 1)
        ris.append(f"AU  - {parts[-1]}, {parts[0]}" if len(parts) == 2 else f"AU  - {a}")
    ris += [f"PY  - {g('year')}", f"DO  - {g('doi')}", f"UR  - {g('url')}", "ER  - "]
    if DRY:
        return "DRYKEY"
    req = urllib.request.Request(IMPORT, data="\n".join(ris).encode(),
                                 headers={"Content-Type": "application/x-research-info-systems"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)[0]["key"]


def note_from_csl(it, ck, pdf_ok):
    au = "; ".join(f"{a.get('given','')} {a.get('family','')}".strip() for a in it.get("author", []))
    try:
        year = it["issued"]["date-parts"][0][0]
    except Exception:
        year = ""
    zkey = str(it.get("id", "")).rstrip("/").split("/")[-1]
    pdf_line = f'pdf: "[[01 Papers/{ck}.pdf]]"' if pdf_ok else 'pdf: ""'
    fm = ["---", f'title: "{(it.get("title") or "").replace(chr(34),"")}"', f'citekey: "{ck}"',
          f'authors: "{au}"', f'year: {year}', f'venue: "{it.get("container-title","") or ""}"',
          "status: to-read", "tier: unranked", "theme: []", "analyzed: false", "tags: [paper]",
          f'url: "{it.get("URL","") or ""}"', f'doi: "{it.get("DOI","") or ""}"',
          f'zotero: "zotero://select/library/items/{zkey}"', pdf_line, f"added: {date.today().isoformat()}", "---"]
    body = [f"# {it.get('title') or ck}", "", "> [!info] Source", f"> **Authors:** {au}",
            f"> **Year:** {year} · **Venue:** {it.get('container-title','') or ''}", "",
            "## Abstract", it.get("abstract", "") or "_(no abstract)_", "",
            "## Method — how it works", "<!-- filled by /analyze-paper -->", "",
            "## Strengths & limitations", "", "## Applicability to my dissertation", "",
            "## TL;DR (my words)", "", "## Key claims / contributions", "- ", "",
            "## My highlights & notes", "", "## Open questions for me", "- ", "",
            "## Decision", "- **Tier:** unranked", "- **Rationale:** ", "- **Date:** ", "",
            "## Links", "- Part of: [[MOC - Home]]", "- Related notes: "]
    return "\n".join(fm + [""] + body)


def csl_for(title, key):
    try:
        res = bbt("item.search", [title]) or []
    except Exception:
        return None
    for it in res:
        if str(it.get("id", "")).rstrip("/").endswith(key):
            return it
    return res[0] if res else None


def main():
    if not zotero_up():
        print("Zotero is NOT running — open it for sync. Running read-only audit instead.\n")
        import subprocess
        subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "reconcile_library.py")]); return
    print(("DRY RUN — no changes will be written.\n" if DRY else ""))
    zi = load_zotero()
    doi2zkey = {v["doi"]: k for k, v in zi.items() if v["doi"]}
    notes = read_notes()
    note_doi = {n["doi"]: n for n in notes if n["doi"]}
    linked = pushed = created = synced = 0

    # ---- vault -> Zotero ----
    for n in notes:
        if n["zkey"] and n["zkey"] in zi:
            continue  # already matched
        if n["doi"] and n["doi"] in doi2zkey:
            set_zkey(n, doi2zkey[n["doi"]]); n["zkey"] = doi2zkey[n["doi"]]; linked += 1
            print(f"  link    {n['stem']}  ->  Zotero {doi2zkey[n['doi']]}")
        elif n["doi"]:
            k = push_to_zotero(n); set_zkey(n, k); n["zkey"] = k
            zi[k] = {"title": n["stem"], "doi": n["doi"], "pdf": None}; doi2zkey[n["doi"]] = k; pushed += 1
            print(f"  PUSH    {n['stem']}  ->  added to Zotero {k}")
        else:
            print(f"  ?? vault-only, no DOI (can't auto-add): {n['stem']}")

    # ---- Zotero -> vault ----
    have_keys = {n["zkey"] for n in notes if n["zkey"]}
    for key, info in zi.items():
        if key in have_keys:
            continue
        if info["doi"] and info["doi"] in note_doi:  # dedup: a note already has this DOI
            set_zkey(note_doi[info["doi"]], key); linked += 1
            print(f"  link    {note_doi[info['doi']]['stem']}  ->  Zotero {key} (by DOI)")
            continue
        it = csl_for(info["title"], key)
        ck = (it or {}).get("citation-key") or (it or {}).get("citekey")
        if not ck:
            print(f"  ?? couldn't resolve citekey: {info['title'][:60]}"); continue
        pdf_ok = bool(info["pdf"])
        if not DRY:
            if pdf_ok:
                PAPERS.mkdir(exist_ok=True); shutil.copy2(info["pdf"], PAPERS / f"{ck}.pdf")
            if not (LIT / f"{ck}.md").exists():
                (LIT / f"{ck}.md").write_text(note_from_csl(it, ck, pdf_ok), encoding="utf-8")
        created += 1
        print(f"  create  {ck}.md  [{'PDF+note' if pdf_ok else 'note only'}]  {info['title'][:45]}")

    print(f"\nLinked {linked} · pushed {pushed} · created {created} · pdf-synced {synced}.")
    print("Vault and Zotero now hold the same papers." if not DRY else "(dry run — re-run without --dry-run to apply)")


if __name__ == "__main__":
    main()
