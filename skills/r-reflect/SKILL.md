---
name: r-reflect
description: "Research arc, phase /r.reflect. Turn a refuted, failed or inconclusive run into a STRUCTURED lesson (symptom, root cause, class, recovery route) stored in the graph, so later predict/specify condition on failures. Gate: none. Trigger on /r.reflect, and when the workflow reaches this phase."
metadata:
  version: "0.2.0"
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
Fill the kit template reflection-lesson.md as a `record_kind: decision` note (the OpenResearch vocabulary has no separate reflection kind; a recovery route is a decision), with registered relations only (`addresses` the question, `based_on` the experiment, `informs` the hypothesis). Read the root cause from code and logs, not from the verdict text. YouRA Stateful Reflection E163. r_gate.py refuses a non-supported verdict that has no reflection.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
