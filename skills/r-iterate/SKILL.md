---
name: r-iterate
description: "Research arc, phase /r.iterate. Decide the next move: refine (method fix to a child), descend (promote a winner), branch (a new sibling), or stop (record why). Gate: none. Trigger on /r.iterate, and when the workflow reaches this phase."
metadata:
  version: "0.2.0"
  arc: "research"
  gate: "none"
  constitution: "IV"
---

# /r.iterate — Decide the next move: refine (method fix to a child), descend (promote a winner), branch (a new sibling), or stop (record why).

**Arc:** research.  **Gate:** none.  **Constitution:** IV.

## Does
Decide the next move: refine (method fix to a child), descend (promote a winner), branch (a new sibling), or stop (record why).

## Produces (persistent state)
the next node or a stop record.

## Binding (how, on OpenResearch + the Obsidian wiki)
orx create-experiment or archive. P1 to P1b is the worked refine example.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
