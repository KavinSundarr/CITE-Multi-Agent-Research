---
description: Fact-check a paper's note against its source PDF (Critic) — verify claims, update the needs-verification flag
argument-hint: <citekey>
---

Run the **Critic** to verify: **$ARGUMENTS**

1. Read the note `02 Literature Notes/$ARGUMENTS.md` — focus on its numbers, Key claims, Method facts, and
   any provenance note (e.g. "analyzed from a preprint").
2. **Independently re-read the source**: extract `01 Papers/$ARGUMENTS.pdf` (use `pdftotext` or read it).
   If there's no PDF, say so — the claims tied to it are **unverifiable**.
3. For each substantive claim/number in the note, check it against the PDF and assign a verdict —
   ✅ supported / ⚠️ weak-or-imprecise / ❌ unsupported / ❔ unverifiable — **citing where in the source**
   (section / table / figure / page). Do **not** treat the note's own wording as evidence; the PDF is the evidence.
4. Check **provenance**: was this analyzed from the actual paper, or a stand-in? If a `needs-verification`
   flag is set, decide whether the real source is now present and the claims hold.
5. **Report** a concise verdict list + an overall judgement. Then update the `needs-verification` state:
   - **clear** it (remove the `flagged:` value and the `needs-verification` tag) only if claims check out and
     provenance is sound;
   - otherwise **keep/set** it with a precise one-line reason.
6. **Recommend** specific fixes for any ⚠️/❌ claim — but do **not** rewrite the note's analysis yourself; the human decides.

Be honest: if you can't reach the source, mark it unverifiable rather than guessing.
