---
name: r-question
description: "Research arc, phase /r.question. Frame a falsifiable question from the objective. Gate: none. Trigger on /r.question, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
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
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.
