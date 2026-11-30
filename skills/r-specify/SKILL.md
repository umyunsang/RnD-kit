---
name: r-specify
description: "Research arc, phase /r.specify. Write the frozen hypothesis spec: claim, mechanism, prior-evidence IDs, frozen judgment rule, falsifier, competing explanations. Gate: GATE A falsifiable. Trigger on /r.specify, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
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
Fill the kit template hypothesis-spec.md; r_citation_f1.py checks the prior-evidence P0 citations are present (p0_recall==1.0). Then REGISTER those cited papers with `rnd register --ids <...>` so each becomes a durable reference node (Zotero / BibTeX via the [reference] adapter), not a dangling inline link — a citation you keep is captured, not just mentioned.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).

## Script
Run it through the CLI: `rnd citation` (field-independent core + swappable adapters, configured in `.rnd-kit/rnd.toml`). Read its JSON; do not narrate a pass you did not compute.
