---
title: "{{title}}"
citekey: "{{citekey}}"
authors: "{{authors}}"
year: {{date | format("YYYY")}}
venue: "{{publicationTitle}}{{conferenceName}}{{proceedingsTitle}}"
status: to-read
tier: unranked
theme: []
analyzed: false
tags: [paper]
url: "{{url}}"
doi: "{{DOI}}"
zotero: "{{desktopURI}}"
pdf: "[[01 Papers/{{citekey}}.pdf]]"
added: {{importDate | format("YYYY-MM-DD")}}
---
# {{title}}

> [!info] Source
> **Authors:** {{authors}}
> **Year:** {{date | format("YYYY")}} · **Venue:** {{publicationTitle}}{{conferenceName}}{{proceedingsTitle}}
> **Topics (Zotero tags):** {{allTags}}
> **Open in Zotero:** [{{citekey}}]({{desktopURI}})

## Abstract
{{abstractNote}}

## Method — how it works
<!-- filled by /analyze-paper -->

## Strengths & limitations
<!-- filled by /analyze-paper -->

## Applicability to my dissertation
<!-- 2-3 concrete ideas tied to my research questions — filled by /analyze-paper -->

## TL;DR (my words)
<!-- your own 2-3 sentence summary -->

## Key claims / contributions
- 

## My highlights & notes
{% for annotation in annotations %}
> {{annotation.annotatedText}}{% if annotation.page %} (p. {{annotation.page}}){% endif %}
{% if annotation.comment %}
> — {{annotation.comment}}
{% endif %}

{% endfor %}

## Open questions for me
- 

## Decision
<!-- set during /analyze-paper, after you confirm the tier -->
- **Tier:** unranked
- **Rationale:** 
- **Date:** 

## Links
- Part of: [[MOC - Home]]
- Related notes: 
