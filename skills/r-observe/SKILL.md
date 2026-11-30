---
name: r-observe
description: "Research arc, phase /r.observe. Re-ground on a new session: read the wiki pipeline graph and pick the open frontier, not the chat history. Gate: none. Trigger on /r.observe, and when the workflow reaches this phase."
metadata:
  version: "0.1.0"
  arc: "research"
  gate: "none"
  constitution: "Arbor E159"
---

# /r.observe — Re-ground on a new session: read the wiki pipeline graph and pick the open frontier, not the chat history.

**Arc:** research.  **Gate:** none.  **Constitution:** Arbor E159.

## Does
Re-ground on a new session: read the wiki pipeline graph and pick the open frontier, not the chat history.

## Produces (persistent state)
the updated frontier (READY/IN_PROGRESS hypotheses).

## Binding (how, on OpenResearch + the Obsidian wiki)
scripts/r_state.py derives the status machine (READY/IN_PROGRESS/VALIDATED/FAILED/BLOCKED) from the Obsidian graph; use orx exp status for live numbers.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `.rnd-kit/memory/research-constitution.md` and
`.rnd-kit/memory/research-workflow.md` for the full gate definitions.

## Script
`r_state.py` (bundled, stdlib-only; the same verified gate used across the kit). Run it and read its JSON; do not narrate a pass you did not compute.
