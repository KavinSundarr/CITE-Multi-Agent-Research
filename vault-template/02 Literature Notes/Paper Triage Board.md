---
title: "Paper Triage Board"
tags: [meta, dashboard]
---
# 🗂️ Paper Triage Board

> Live view of every paper by **importance tier**. Needs **Reading view** (`Ctrl+E`) to render.
> Tiers and the analysis loop are defined in [[workflow]]. Run `/analyze-paper <citekey>` to process one.

## ⏳ To analyze  (`unranked`)
```dataview
TABLE WITHOUT ID file.link AS Paper, year AS Year, status AS Status
FROM "02 Literature Notes"
WHERE tier = "unranked"
SORT year DESC
```

## 🔵 Core
```dataview
TABLE WITHOUT ID file.link AS Paper, year AS Year, theme AS Theme
FROM "02 Literature Notes"
WHERE tier = "core"
SORT year DESC
```

## 🟢 Important
```dataview
TABLE WITHOUT ID file.link AS Paper, year AS Year, theme AS Theme
FROM "02 Literature Notes"
WHERE tier = "important"
SORT year DESC
```

## ⚪ Background
```dataview
TABLE WITHOUT ID file.link AS Paper, year AS Year, theme AS Theme
FROM "02 Literature Notes"
WHERE tier = "background"
SORT year DESC
```

## 🗑️ Discarded  (with reason)
```dataview
TABLE WITHOUT ID file.link AS Paper, year AS Year
FROM "02 Literature Notes"
WHERE tier = "discarded"
SORT year DESC
```

## 📊 Counts
```dataview
TABLE WITHOUT ID tier AS Tier, length(rows) AS Papers
FROM "02 Literature Notes"
WHERE tier
GROUP BY tier
```
