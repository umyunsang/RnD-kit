---
name: r-tasks
description: "Research arc, phase /r.tasks. Break into tasks: create the node, implement the change, add instrumentation, write the pre-registered brief, unit tests. Gate: none. Trigger on /r.tasks, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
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
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
