---
name: r-finalize
description: "Publication arc, phase /r.finalize. Run the blocking integrity checklist before and after review, then build the submission PDF. Gate: GATE integrity-2.5/4.5. Trigger on /r.finalize, and when the workflow reaches this phase."
metadata:
  version: "0.1.3"
  arc: "publication"
  gate: "GATE integrity-2.5/4.5"
  constitution: "all"
---

# /r.finalize — Run the blocking integrity checklist before and after review, then build the submission PDF.

**Arc:** publication.  **Gate:** GATE integrity-2.5/4.5.  **Constitution:** all.

## Does
Run the blocking integrity checklist before and after review, then build the submission PDF.

## Produces (persistent state)
final_paper.pdf and QA artifacts.

## Binding (how, on OpenResearch + the Obsidian wiki)
academic integrity gates E164; paper-orchestra or orx-paper for the LaTeX build.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
