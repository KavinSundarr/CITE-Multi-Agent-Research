---
description: Wire an analyzed paper into the knowledge graph (07 Concepts/) — Librarian proposes edges, human confirms
argument-hint: <citekey>
---

Run the **Librarian** procedure for: **$ARGUMENTS**

1. Read `CLAUDE.md` and `workflow.md` for context, then list `07 Concepts/` to load the current graph
   (so you reuse existing concepts and don't create duplicates).
2. Read the paper note for "$ARGUMENTS" in `02 Literature Notes/` — focus on its Method, Strengths &
   limitations, Applicability, and Decision sections. (If it isn't analyzed yet, say so and stop.)
3. Identify the entities it involves:
   - **Methods / levers** it uses, **Evaluation axes** it touches, **Gaps** it surfaces, **Contribution** ideas.
4. For each, decide: link to an **existing** `07 Concepts/` node (preferred), or propose a **new** node
   (state why nothing existing fits).
5. **Report**: list the proposed paper↔concept edges and any proposed new concepts, each with one line of
   reasoning. Then **STOP and ask the human to confirm** — do not modify anything yet.
6. After the human confirms, apply the changes:
   - add "$ARGUMENTS" to each linked concept note's `papers` frontmatter list and its `## Appears in` section;
   - create approved new concept notes in `07 Concepts/` using the convention (`type`, `tags`, `papers`, `related`);
   - add a `concepts: ["[[..]]", ...]` field to the paper note's frontmatter.
7. Confirm the [[Knowledge Graph]] dashboard will reflect the additions, and summarize what changed.

Reuse before creating. Cite where each entity comes from. The human confirms every new concept and edge.
