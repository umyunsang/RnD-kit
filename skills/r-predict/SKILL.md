---
name: r-predict
description: "Research arc, phase /r.predict. Forecast the outcome and the expected epistemic gain; prune low-gain or confounded arms before spending a run. Gate: GATE C worth-running. Trigger on /r.predict, and when the workflow reaches this phase."
metadata:
  version: "0.1.1"
  arc: "research"
  gate: "GATE C worth-running"
  constitution: "VII"
---

# /r.predict — Forecast the outcome and the expected epistemic gain; prune low-gain or confounded arms before spending a run.

**Arc:** research.  **Gate:** GATE C worth-running.  **Constitution:** VII.

## Does
Forecast the outcome and the expected epistemic gain; prune low-gain or confounded arms before spending a run.

## Produces (persistent state)
a prediction block in the spec.

## Binding (how, on OpenResearch + the Obsidian wiki)
JANUS predict-before-execute E162.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
