---
title: "Dashboard"
tags: [meta, dashboard]
---
# 📊 Research Dashboard

> Live overview of the whole project. Open in **Reading view** (`Ctrl+E`). The cards need Dataview's
> **JS queries** enabled (Settings → Dataview → *Enable JavaScript Queries*); the tables work regardless.
> For the AI's read of "what next", run `/research status`.

```dataviewjs
const lit = dv.pages('"02 Literature Notes"').where(p => p.citekey);
const total = lit.length;
const analyzed = lit.where(p => p.analyzed === true).length;
const pct = total ? Math.round(analyzed / total * 100) : 0;
const tc = t => lit.where(p => p.tier === t).length;
const concepts = dv.pages('"07 Concepts"');
const openGaps = concepts.where(p => p.type === "gap" && (!p.related || dv.array(p.related).length === 0));
const needsVerify = lit.where(p => (p.flagged && String(p.flagged).includes("needs-verification")) || (p.tags && dv.array(p.tags).includes("needs-verification")));
const unread = lit.where(p => p.analyzed !== true);

const card = (l, v, c) => `<div style="background:var(--background-secondary);border-radius:8px;padding:.7rem 1rem;min-width:88px"><div style="font-size:12px;color:var(--text-muted)">${l}</div><div style="font-size:22px;font-weight:600;color:${c || 'var(--text-normal)'}">${v}</div></div>`;
dv.el("div", `<div style="display:flex;flex-wrap:wrap;gap:10px;margin:.2rem 0">${card("Papers", total)}${card("Analyzed", analyzed)}${card("Core", tc("core"))}${card("Open gaps", openGaps.length)}${card("Needs verify", needsVerify.length, needsVerify.length ? "var(--text-error)" : null)}</div><div style="margin:.8rem 0"><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">Library analyzed — ${analyzed}/${total} (${pct}%)</div><div style="height:8px;background:var(--background-modifier-border);border-radius:99px;overflow:hidden"><div style="width:${pct}%;height:100%;background:var(--text-accent)"></div></div></div>`);

let next;
if (total === 0) next = "Vault empty → run **/research new**";
else if (unread.length) next = `Analyze next → **/analyze-paper ${unread.first().citekey}**`;
else next = "All analyzed → run **/discover** to expand, or update the Synthesis";
dv.paragraph(`> [!tip] Next step\n> ${next}`);
```

## 🗂️ Triage by tier
```dataview
TABLE WITHOUT ID tier AS Tier, length(rows) AS Papers
FROM "02 Literature Notes"
WHERE tier
GROUP BY tier
```

## 📚 Reading queue (unanalyzed)
```dataview
TABLE WITHOUT ID file.link AS Paper, year AS Year, tier AS Tier
FROM "02 Literature Notes"
WHERE analyzed != true AND citekey
SORT year DESC
```

## 🕸️ Knowledge graph
```dataviewjs
const c = dv.pages('"07 Concepts"');
const cc = t => c.where(p => p.type === t).length;
dv.paragraph(`**${cc("method")}** methods · **${cc("eval")}** eval axes · **${cc("gap")}** gaps · **${cc("contribution")}** contributions`);
const open = c.where(p => p.type === "gap" && (!p.related || dv.array(p.related).length === 0));
dv.paragraph(`Gaps with no contribution yet: **${open.length}**`);
if (open.length) dv.list(open.map(p => p.file.link));
```

## 🚩 Needs verification
```dataview
LIST
FROM "02 Literature Notes"
WHERE contains(tags, "needs-verification") OR flagged = "needs-verification"
```

## ⚡ Quick links
- [[Paper Triage Board]] · [[Knowledge Graph]] · [[Synthesis - Findings, Gaps & Contribution Directions]] · [[Reading List]] · [[06 Instructions/Project Log]]
- Parity check (vault ↔ Zotero): run `/sync-library` (or `python scripts/sync_library.py --dry-run`)
