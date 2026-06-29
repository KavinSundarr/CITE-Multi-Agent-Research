---
description: Screen a /discover shortlist against the project scope — labels each paper Include / Maybe / Exclude
argument-hint: <discovery note name>  |  (empty = most recent Discovery note in 00 Inbox)
---

Run the **Screener** on: **$ARGUMENTS**

1. Read `CLAUDE.md` for the topic, research questions, and the **Scope** (inclusion/exclusion) section.
   If scope isn't defined there, infer it and ask the human to confirm before screening.
2. Open the target discovery shortlist:
   - if "$ARGUMENTS" names a note → use it;
   - if empty → use the most recently modified `00 Inbox/Discovery - *.md`.
3. Apply the criteria from `CLAUDE.md`:
   - ✅ **Include** — squarely on-topic; directly bears on a research question.
   - 🟡 **Maybe** — adjacent; relevant only if it touches the core questions. Say why it's borderline.
   - ❌ **Exclude** — out of scope. Say why.
   Use each candidate's title / venue / Scout relevance note (and abstract if present). Don't fetch new data.
4. Add a `## Screening` section to the discovery note with one labelled line per candidate (verdict + reason).
5. Summarise: **Include** (add these to Zotero), **Maybe** (my call), **Exclude** (skipped + why).
6. Remind me to add the chosen ones to **Zotero** (Add by Identifier / connector) → then `/sync-library`.

Recommend only — don't add papers. Flag anything you're unsure about instead of forcing a verdict.
