---
name: r-verify
description: "Research arc, phase /r.verify. Judge against the FROZEN rule only; classify supported/refuted/inconclusive/gray-band; guard the four discovery errors. Delegate the verdict to a model that did not run the experiment. Gate: none. Trigger on /r.verify, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "none"
  constitution: "VI, VIII"
---

# /r.verify — Judge against the FROZEN rule only; classify supported/refuted/inconclusive/gray-band; guard the four discovery errors. Delegate the verdict to a model that did not run the experiment.

**Arc:** research.  **Gate:** none.  **Constitution:** VI, VIII.

## Does
Judge against the FROZEN rule only; classify supported/refuted/inconclusive/gray-band; guard the four discovery errors. Delegate the verdict to a model that did not run the experiment.

## Produces (persistent state)
a verdict in the hypothesis note and ledger RUN/JSON rows.

## Binding (how, on OpenResearch + the Obsidian wiki)
orx-results and orx-logs; the delegate tool for an independent judge; r_citation_f1.py audits cited claims.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.

## Script
`r_citation_f1.py` (bundled, stdlib-only; the same verified gate used across the kit). Run it and read its JSON; do not narrate a pass you did not compute.
