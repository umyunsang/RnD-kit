---
name: r-outline
description: "Publication arc, phase /r.outline. Turn the materials (idea plus experimental log) into a structured outline. Gate: none. Trigger on /r.outline, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "publication"
  gate: "none"
  constitution: "III"
---

# /r.outline — Turn the materials (idea plus experimental log) into a structured outline.

**Arc:** publication.  **Gate:** none.  **Constitution:** III.

## Does
Turn the materials (idea plus experimental log) into a structured outline.

## Produces (persistent state)
outline.json.

## Binding (how, on OpenResearch + the Obsidian wiki)
PaperOrchestra OutlineAgent E172, date-bounded by research_cutoff.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.
