---
name: r-litreview
description: "Publication arc, phase /r.litreview. Search Semantic Scholar per section, prioritize P0 (must-have) vs P1, emit references.bib and citation_map.json. Gate: GATE citation-integrity. Trigger on /r.litreview, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
  arc: "publication"
  gate: "GATE citation-integrity"
  constitution: "VIII"
---

# /r.litreview — Search Semantic Scholar per section, prioritize P0 (must-have) vs P1, emit references.bib and citation_map.json.

**Arc:** publication.  **Gate:** GATE citation-integrity.  **Constitution:** VIII.

## Does
Search Semantic Scholar per section, prioritize P0 (must-have) vs P1, emit references.bib and citation_map.json.

## Produces (persistent state)
references.bib and citation_map.json.

## Binding (how, on OpenResearch + the Obsidian wiki)
PaperOrchestra HybridLiterature E172; r_citation_f1.py is the gate (p0_recall==1.0); orx-lit-review for retrieval. Register every retained paper with `rnd register --ids <...>` (the [reference] adapter: Zotero's idempotent capture, or BibTeX) so the reference set is a durable, de-duplicated node set.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).

## Script
Run it through the CLI: `rnd citation` (field-independent core + swappable adapters, configured in `.rnd-kit/rnd.toml`). Read its JSON; do not narrate a pass you did not compute.
