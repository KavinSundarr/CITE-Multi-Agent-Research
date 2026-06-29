---
title: "Knowledge Graph"
tags: [moc, graph]
---
# 🕸️ Knowledge Graph

> The machine-queryable layer of the vault (Phase 1). Entities live in `07 Concepts/`; the links
> are the edges. Open Obsidian's **graph view** to see papers cluster around methods, gaps and
> contributions. Needs **Reading view** (`Ctrl+E`) for the tables below.
> Built from [[Synthesis - Findings, Gaps & Contribution Directions]]. Grow it with the Librarian agent (next).

## 🛠️ Methods (generation-improvement levers)
```dataview
TABLE WITHOUT ID file.link AS Method, papers AS "Papers", related AS "Relates to"
FROM "07 Concepts"
WHERE type = "method"
SORT file.name
```

## 📏 Evaluation axes
```dataview
TABLE WITHOUT ID file.link AS "Eval axis", papers AS "Papers", related AS "Relates to"
FROM "07 Concepts"
WHERE type = "eval"
SORT file.name
```

## 🕳️ Gaps  →  ✨ Contributions that close them
```dataview
TABLE WITHOUT ID file.link AS Gap, papers AS "Observed in", related AS "Rectified by"
FROM "07 Concepts"
WHERE type = "gap"
SORT file.name
```

## ✨ Contribution candidates
```dataview
TABLE WITHOUT ID file.link AS Contribution, related AS "Closes gap", papers AS "Evidence"
FROM "07 Concepts"
WHERE type = "contribution"
SORT file.name
```

## 📊 Counts
```dataview
TABLE WITHOUT ID type AS Type, length(rows) AS Nodes
FROM "07 Concepts"
WHERE type
GROUP BY type
```

## Links
- Part of: [[MOC - Home]] · built from [[Synthesis - Findings, Gaps & Contribution Directions]]
