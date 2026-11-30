---
name: r-revise
description: "Publication arc, phase /r.revise. Apply the review; in re-review mode, check whether the revision addresses each comment. Gate: none. Trigger on /r.revise, and when the workflow reaches this phase."
metadata:
  version: "0.1.1"
  arc: "publication"
  gate: "none"
  constitution: "II"
---

# /r.revise — Apply the review; in re-review mode, check whether the revision addresses each comment.

**Arc:** publication.  **Gate:** none.  **Constitution:** II.

## Does
Apply the review; in re-review mode, check whether the revision addresses each comment.

## Produces (persistent state)
a revised manuscript and a response matrix.

## Binding (how, on OpenResearch + the Obsidian wiki)
academic re-review mode E164.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
