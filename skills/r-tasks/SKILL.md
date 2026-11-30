---
name: r-tasks
description: "Research arc, phase /r.tasks. Break into tasks: create the node, implement the change, add instrumentation, write the pre-registered brief, unit tests. Gate: none. Trigger on /r.tasks, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "none"
  constitution: "II, III"
---

# /r.tasks — Break into tasks: create the node, implement the change, add instrumentation, write the pre-registered brief, unit tests.

**Arc:** research.  **Gate:** none.  **Constitution:** II, III.

## Does
Break into tasks: create the node, implement the change, add instrumentation, write the pre-registered brief, unit tests.

## Produces (persistent state)
a task list in the plan.

## Binding (how, on OpenResearch + the Obsidian wiki)
Plain checklist; keep each task evidence-linked.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.
