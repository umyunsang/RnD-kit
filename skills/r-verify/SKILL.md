---
name: r-verify
description: "Research arc, phase /r.verify. Judge against the FROZEN rule only; classify supported/refuted/inconclusive/gray-band; guard the four discovery errors. Delegate the verdict to a model that did not run the experiment. Gate: none. Trigger on /r.verify, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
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
orx-results and orx-logs; the delegate tool for an independent judge; r_citation_f1.py audits cited claims. Before calling a null a refutation, prove the intervention fired (`rnd check --fires`); a dead intervention is an implementation error. Check the success metric counts real progress, not an incidental side effect. Then write the verdict where people read it: append a `## 결과` / `## Result` section (verdict, decisive numbers with run ids, cause, next move) to the experiment node's notes with `orx exp desc ID` (read, append, write back), and set the node's view headline to the measure that answers its question. The wiki mirrors the tree; it does not replace it. `rnd check --orx-exp ID` fails while the notes hold no result. Append every ledger row with `rnd ledger append` (never by hand): it validates the schema at write, so a bad row (an unknown kind, a non-numeric line-number locator) is refused before it can crash the governance/export stage. Governance is separate from the run's validity — a broken ledger row is a finding to fix, not a reason to discard valid trials (arXiv:2611.23678).

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).

## Script
Run it through the CLI: `rnd citation` (field-independent core + swappable adapters, configured in `.rnd-kit/rnd.toml`). Read its JSON; do not narrate a pass you did not compute.
