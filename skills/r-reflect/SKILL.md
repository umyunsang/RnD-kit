---
name: r-reflect
description: "Research arc, phase /r.reflect. Turn a refuted, failed or inconclusive run into a STRUCTURED lesson (symptom, root cause, class, recovery route) stored in the graph, so later predict/specify condition on failures. Gate: none. Trigger on /r.reflect, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "none"
  constitution: "VI"
---

# /r.reflect — Turn a refuted, failed or inconclusive run into a STRUCTURED lesson (symptom, root cause, class, recovery route) stored in the graph, so later predict/specify condition on failures.

**Arc:** research.  **Gate:** none.  **Constitution:** VI.

## Does
Turn a refuted, failed or inconclusive run into a STRUCTURED lesson (symptom, root cause, class, recovery route) stored in the graph, so later predict/specify condition on failures.

## Produces (persistent state)
a wiki record_kind=reflection lesson note.

## Binding (how, on OpenResearch + the Obsidian wiki)
Fill templates/reflection-lesson.md; YouRA Stateful Reflection E163. r_gate.py refuses a non-supported verdict that has no reflection.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.
