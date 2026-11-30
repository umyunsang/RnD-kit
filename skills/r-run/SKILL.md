---
name: r-run
description: "Research arc, phase /r.run. Smoke run (not data) then fix defects as classified patches, then launch the gated run. Gate: GATE E harness-healthy. Trigger on /r.run, and when the workflow reaches this phase."
metadata:
  version: "0.1.2"
  arc: "research"
  gate: "GATE E harness-healthy"
  constitution: "6/8/9"
---

# /r.run — Smoke run (not data) then fix defects as classified patches, then launch the gated run.

**Arc:** research.  **Gate:** GATE E harness-healthy.  **Constitution:** 6/8/9.

## Does
Smoke run (not data) then fix defects as classified patches, then launch the gated run.

## Produces (persistent state)
an orx run and a raw bundle.

## Binding (how, on OpenResearch + the Obsidian wiki)
orx exp run; orx-compute and orx-experiment-runs for sizing and watching. The smoke must show the intervention firing: `rnd check ... --log <orch log> --fires '<signature regex>'`. Zero hits = a dead intervention; fix the trigger before spending a data run (learned from two dead interventions in a row).

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
