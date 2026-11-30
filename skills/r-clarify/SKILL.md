---
name: r-clarify
description: "Research arc, phase /r.clarify. De-risk: metric unambiguous, regime feasible via smoke, leakage guarded, competing explanation separable. Gate: GATE B feasible-and-clean. Trigger on /r.clarify, and when the workflow reaches this phase."
metadata:
  version: "0.2.0"
  arc: "research"
  gate: "GATE B feasible-and-clean"
  constitution: "II, 4/7/8"
---

# /r.clarify — De-risk: metric unambiguous, regime feasible via smoke, leakage guarded, competing explanation separable.

**Arc:** research.  **Gate:** GATE B feasible-and-clean.  **Constitution:** II, 4/7/8.

## Does
De-risk: metric unambiguous, regime feasible via smoke, leakage guarded, competing explanation separable.

## Produces (persistent state)
a spec update and a clarify log.

## Binding (how, on OpenResearch + the Obsidian wiki)
Note edit; run a smoke check before committing the metric. Confirm three things before planning: the regime contains the failure mode the hypothesis targets (its base rate in the control), the intervention's trigger is reachable within the run budget, and the success metric counts real progress rather than an incidental side effect.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
