---
name: r-observe
description: "Research arc, phase /r.observe. Re-ground on a new session: read the wiki pipeline graph and pick the open frontier, not the chat history. Gate: none. Trigger on /r.observe, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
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
`rnd observe` (field-independent core + the configured state adapter in rnd.toml) derives the status machine (READY/IN_PROGRESS/VALIDATED/FAILED/BLOCKED) from the Obsidian graph; use orx exp status for live numbers. It also reports `gaps` — experiments that `tests` no hypothesis — close them before planning.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).

## Script
Run it through the CLI: `rnd observe` (field-independent core + swappable adapters, configured in `.rnd-kit/rnd.toml`). Read its JSON; do not narrate a pass you did not compute.
