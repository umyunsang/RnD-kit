---
name: r-question
description: "Research arc, phase /r.question. Frame a falsifiable question from the objective. Gate: none. Trigger on /r.question, and when the workflow reaches this phase."
metadata:
  version: "0.1.2"
  arc: "research"
  gate: "none"
  constitution: "III"
---

# /r.question — Frame a falsifiable question from the objective.

**Arc:** research.  **Gate:** none.  **Constitution:** III.

## Does
Frame a falsifiable question from the objective.

## Produces (persistent state)
a wiki record_kind=question note.

## Binding (how, on OpenResearch + the Obsidian wiki)
Write with orx-research-wiki / research-memory.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
