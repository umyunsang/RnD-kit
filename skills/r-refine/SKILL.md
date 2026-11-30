---
name: r-refine
description: "Publication arc, phase /r.refine. Content reflection and refinement pass, on a SEPARATE model from the writer. Gate: none. Trigger on /r.refine, and when the workflow reaches this phase."
metadata:
  version: "0.1.1"
  arc: "publication"
  gate: "none"
  constitution: "VI"
---

# /r.refine — Content reflection and refinement pass, on a SEPARATE model from the writer.

**Arc:** publication.  **Gate:** none.  **Constitution:** VI.

## Does
Content reflection and refinement pass, on a SEPARATE model from the writer.

## Produces (persistent state)
a refined manuscript.

## Binding (how, on OpenResearch + the Obsidian wiki)
PaperOrchestra ContentRefinement with the writer/reflection model split E172.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
