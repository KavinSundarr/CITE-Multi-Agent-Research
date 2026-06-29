# Command reference

All commands run inside your vault (Claudian, or Claude Code with the vault as the working directory).
Every command **recommends**; you confirm. See [architecture.md](architecture.md) for the big picture.

## Orchestration
| Command | Args | Does |
|---------|------|------|
| `/research` | `status` · `continue` · `new` | Surveys state + recommends the next step (`status`), or conducts the whole gated pipeline (`continue` on an established vault, `new` from an empty one). Start with `/research status`. |

## Find & screen
| Command | Args | Does |
|---------|------|------|
| `/discover` | `<topic>` · (empty) | Finds papers via Semantic Scholar. Empty = snowball from your `core`/`important` papers, or a seed search from `CLAUDE.md` on a fresh vault. Saves a shortlist to `00 Inbox/`. |
| `/screen` | `<discovery note>` · (empty) | Labels a shortlist **Include / Maybe / Exclude** against your scope (from `CLAUDE.md`). |

## Collect
| Command | Args | Does |
|---------|------|------|
| `/sync-library` | `--dry-run` | Keeps Zotero ⇄ vault holding the same papers (bidirectional, DOI-deduped). Creates notes + PDFs for Zotero papers; links/pushes vault-only papers. Needs Zotero open. |

## Read & map
| Command | Args | Does |
|---------|------|------|
| `/analyze-paper` | `<citekey>` | Reads the full PDF → Method / Strengths / Applicability, recommends a tier (you confirm). |
| `/map-concepts` | `<citekey>` | Extracts the paper's methods/gaps/contributions into the knowledge graph (`07 Concepts/`). |

## Write & verify
| Command | Args | Does |
|---------|------|------|
| `/draft` | `lit-review <theme>` · `rq1` · `rq2` · `gaps` · `outline` | Drafts a cited section into `05 Dissertation/`, grounded only in your notes (`[@citekey]`). |
| `/verify` | `<citekey>` | Fact-checks a note's claims against its source PDF; updates the `needs-verification` flag. |
| `/verify-draft` | `<section>` | Checks every `[@citekey]` claim in a draft against its source (supported / weak / unsupported / unverifiable). |

## Typical loop
```
/research status                  # where am I, what next?
/discover <topic>  →  /screen     # find + filter
(add Includes to Zotero)  →  /sync-library
/analyze-paper <citekey>  →  /map-concepts <citekey>
… repeat …  →  update the Synthesis note
/draft outline  →  /verify-draft outline
```
