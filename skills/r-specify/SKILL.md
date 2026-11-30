---
name: r-specify
description: "Research arc, phase /r.specify. Write the frozen hypothesis spec: claim, mechanism, prior-evidence IDs, frozen judgment rule, falsifier, competing explanations. Gate: GATE A falsifiable. Trigger on /r.specify, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "GATE A falsifiable"
  constitution: "I, II, VI"
---

# /r.specify — Write the frozen hypothesis spec: claim, mechanism, prior-evidence IDs, frozen judgment rule, falsifier, competing explanations.

**Arc:** research.  **Gate:** GATE A falsifiable.  **Constitution:** I, II, VI.

## Does
Write the frozen hypothesis spec: claim, mechanism, prior-evidence IDs, frozen judgment rule, falsifier, competing explanations.

## Produces (persistent state)
a frozen wiki record_kind=hypothesis note and a tests edge target.

## Binding (how, on OpenResearch + the Obsidian wiki)
Fill templates/hypothesis-spec.md; r_citation_f1.py checks the prior-evidence P0 citations are present (p0_recall==1.0).

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.

## Script
`r_citation_f1.py` (bundled, stdlib-only; the same verified gate used across the kit). Run it and read its JSON; do not narrate a pass you did not compute.
