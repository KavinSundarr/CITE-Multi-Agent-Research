---
description: Fact-check a drafted dissertation section (Critic) — every [@citekey] claim against its source
argument-hint: <section name in 05 Dissertation/>
---

Run the **Critic** on the draft: **$ARGUMENTS**

1. Read `05 Dissertation/$ARGUMENTS.md`.
2. Extract every **claim** and the `[@citekey]` it cites. Flag:
   - any claim with **no citation**;
   - any `[@citekey]` that **doesn't resolve** to a note in `02 Literature Notes/`.
3. For each cited claim, **independently check the source** (the note and, where present,
   `01 Papers/<citekey>.pdf`) and assign a verdict — ✅ supported / ⚠️ weak-or-imprecise / ❌ unsupported /
   ❔ unverifiable — citing where in the source. The draft's wording is what's under test, not the evidence.
4. **Report** a claim-by-claim table (claim · citekey · verdict · note) and an overall pass/concerns summary.
5. **Recommend** fixes (correct the citation, soften an overstated claim, add a missing source, or cut it) —
   but do **not** edit the draft yourself; the human applies changes.

A dissertation lives or dies on accurate citation — be strict, and mark anything you can't confirm as unverifiable.
