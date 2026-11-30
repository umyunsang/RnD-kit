---
name: r-analyze
description: "Research arc, phase /r.analyze. Cross-artifact audit: the spec frozen rule equals the brief decided, the mirror tests the hypothesis (graph gap 0), the control arm is present, no post-hoc drift. Gate: GATE D consistent. Trigger on /r.analyze, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "GATE D consistent"
  constitution: "II, III, IX"
---

# /r.analyze — Cross-artifact audit: the spec frozen rule equals the brief decided, the mirror tests the hypothesis (graph gap 0), the control arm is present, no post-hoc drift.

**Arc:** research.  **Gate:** GATE D consistent.  **Constitution:** II, III, IX.

## Does
Cross-artifact audit: the spec frozen rule equals the brief decided, the mirror tests the hypothesis (graph gap 0), the control arm is present, no post-hoc drift.

## Produces (persistent state)
an analyze report (pass/fail JSON).

## Binding (how, on OpenResearch + the Obsidian wiki)
r_gate.py plus orx exp view --check. Fix any gap before r-run.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.

## Script
`r_gate.py` (bundled, stdlib-only; the same verified gate used across the kit). Run it and read its JSON; do not narrate a pass you did not compute.
