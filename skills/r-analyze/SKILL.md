---
name: r-analyze
description: "Research arc, phase /r.analyze. Cross-artifact audit: the spec frozen rule equals the brief decided, the mirror tests the hypothesis (graph gap 0), the control arm is present, no post-hoc drift. Gate: GATE D consistent. Trigger on /r.analyze, and when the workflow reaches this phase."
metadata:
  version: "0.2.0"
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
r_gate.py plus orx exp view --check. Add `--vocab <registry note>` so every record_kind and relation is registered (an unregistered one breaks the pipeline graph). Fix any gap before r-run.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).

## Script
Run it through the CLI: `rnd check` (field-independent core + swappable adapters, configured in `.rnd-kit/rnd.toml`). Read its JSON; do not narrate a pass you did not compute.
