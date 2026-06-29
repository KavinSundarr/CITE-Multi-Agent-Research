---
description: Find candidate papers via Semantic Scholar and propose a shortlist (you add chosen ones via the Zotero connector)
argument-hint: <topic>  |  (empty = snowball from your core papers)
---

Run the **Scout** discovery procedure. Request: **$ARGUMENTS**

1. Read `CLAUDE.md` for the dissertation topic/scope.
2. Decide the search:
   - If "$ARGUMENTS" names a topic → search Semantic Scholar on it.
   - If empty:
     - if the vault has `tier: core`/`important` papers → **snowball** from them: find papers that
       **cite** them, that they **reference**, and **recommendations** from them;
     - if the vault has **no analyzed papers yet (fresh start / new research)** → do a **seed search**
       using the **topic and research questions in `CLAUDE.md`** (and ask me to confirm/refine the
       search terms first if they're broad).
   Use the `mcp__semantic-scholar__*` tools (or the public S2 API if the MCP tools aren't available).
3. **Dedupe** against the existing library: read `02 Literature Notes/` (citekeys + `title:`/`doi:`),
   and drop candidates already present (flag near-duplicates).
4. Present a ranked **shortlist of NEW candidates**: title · authors · year · venue · citation count ·
   one-line "why relevant to my topic" · link/DOI. Most relevant first.
5. Offer to save it to `00 Inbox/Discovery - <topic-or-date>.md` as a worklist.
6. Remind me to add the ones I want via the **Zotero Chrome connector** → import as a note → `/analyze-paper`.

**Do not add papers to Zotero or create literature notes yourself.** Suggest only; I curate and add. Flag uncertainty.
