---
name: r-backprop
description: "Research arc, phase /r.backprop. Distill ONE reusable insight upward (parent direction, global priors or skills); update the belief and exploration state. Gate: none. Trigger on /r.backprop, and when the workflow reaches this phase."
metadata:
  version: "0.1.2"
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
orx exp desc; E159/E161/E162. Record every decision on the node it concerns, including a child pruned before it ran (it gets no node: write the pruning and its evidence into the parent's notes).

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
