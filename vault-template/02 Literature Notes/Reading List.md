---
title: "Reading List"
tags: [meta]
---
# 📚 Reading List

> **Note:** The live tables below need the **Dataview** community plugin.
> Until it's installed they'll show as code. Ask Claude to "install the Dataview
> plugin" or get it from Settings → Community plugins → Browse → "Dataview".

They auto-update from the `status:` field in each Paper Note — no manual upkeep.

## 🔴 To read
```dataview
TABLE year AS Year, authors AS Authors
FROM "02 Literature Notes"
WHERE status = "to-read"
SORT year DESC
```

## 🟡 Reading now
```dataview
TABLE year AS Year, authors AS Authors
FROM "02 Literature Notes"
WHERE status = "reading"
SORT year DESC
```

## 🟢 Done
```dataview
TABLE year AS Year, authors AS Authors, tags AS Tags
FROM "02 Literature Notes"
WHERE status = "read"
SORT year DESC
```
