---
title: START HERE
tags: [meta, home]
---
# 🧠 Dissertation Second Brain — Start Here

This vault is your dissertation knowledge base. Everything is plain markdown, stored locally — nothing is ever lost. The goal is not to *file* notes, but to *link* them so you (and Claude) can always find the context later.

## The system in one minute

Three note types do most of the work:

| Type | Folder | What goes in it |
|------|--------|-----------------|
| **Literature note** | `02 Literature Notes/` | One note per paper — your summary, key claims, quotes, your take |
| **Permanent note** | `03 Permanent Notes/` | One *idea* in your own words, source-independent |
| **MOC (Map of Content)** | `04 MOCs/` | Index/hub note that links out to a cluster of notes |

**The golden rule:** every note links to at least one other note with `[[double brackets]]`. That web of links *is* the second brain.

## Folders

- `00 Inbox/` — dump any thought here fast, organize later. Never lose an idea.
- `01 Papers/` — store PDFs here.
- `02 Literature Notes/` — one summary note per paper. See [[Reading List]].
- `03 Permanent Notes/` — your distilled ideas, in your own words.
- `04 MOCs/` — hub notes. Start at [[MOC - Home]].
- `05 Dissertation/` — actual chapter drafts.
- `06 Instructions/` — supervisor notes, methodology, requirements.
- `99 Daily/` — daily log.
- `_templates/` — note templates (Paper Note, Permanent Note, MOC, Daily Note).

## Daily workflow

1. **Capture** → anything into `00 Inbox/` or today's daily note.
2. **Process a paper** → drop PDF in `01 Papers/`, make a Literature Note from the `Paper Note` template, pull out 1–3 Permanent Notes, link them to a MOC.
3. **Connect** → every new note gets at least one `[[link]]`.
4. **Synthesize** → use Claude (Claudian sidebar) to draft and find gaps.

## Using Claude (Claudian) as your retrieval engine

Your whole vault is Claude's working directory, so it can read and reason across *every* note at once. Try asking it:

- "Read everything in `02 Literature Notes/` and group the papers by theme."
- "Summarize the new PDF in `01 Papers/` into my Paper Note template format."
- "Draft a related-work paragraph from my notes tagged #retrieval, and flag gaps I haven't covered."
- "Which of my permanent notes contradict each other?"

This is what stops context from living only in your head — it lives in the vault, and Claude retrieves it on demand.
