---
name: r-outline
description: "Publication arc, phase /r.outline. Turn the materials (idea plus experimental log) into a structured outline. Gate: none. Trigger on /r.outline, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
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
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
