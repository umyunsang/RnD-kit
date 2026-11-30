---
name: r-plan
description: "Research arc, phase /r.plan. Experiment plan: tree parent, an equal-budget control arm, instrumentation, the ONE code change. Gate: none. Trigger on /r.plan, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "none"
  constitution: "IV, V, IX"
---

# /r.plan — Experiment plan: tree parent, an equal-budget control arm, instrumentation, the ONE code change.

**Arc:** research.  **Gate:** none.  **Constitution:** IV, V, IX.

## Does
Experiment plan: tree parent, an equal-budget control arm, instrumentation, the ONE code change.

## Produces (persistent state)
an orx experiment node and a run brief with decided.

## Binding (how, on OpenResearch + the Obsidian wiki)
orx create-experiment; orx-experiment-tree. The brief decided field freezes the rule.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.
