---
name: r-backprop
description: "Research arc, phase /r.backprop. Distill ONE reusable insight upward (parent direction, global priors or skills); update the belief and exploration state. Gate: none. Trigger on /r.backprop, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "none"
  constitution: "VI"
---

# /r.backprop — Distill ONE reusable insight upward (parent direction, global priors or skills); update the belief and exploration state.

**Arc:** research.  **Gate:** none.  **Constitution:** VI.

## Does
Distill ONE reusable insight upward (parent direction, global priors or skills); update the belief and exploration state.

## Produces (persistent state)
an insight in the parent note and an optional skill note.

## Binding (how, on OpenResearch + the Obsidian wiki)
orx exp desc; E159/E161/E162.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.
