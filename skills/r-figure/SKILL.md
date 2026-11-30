---
name: r-figure
description: "Publication arc, phase /r.figure. Produce source-grounded editable figures (facts plus provenance), scored by SciFig-Eval. Gate: GATE SciFig-Eval. Trigger on /r.figure, and when the workflow reaches this phase."
metadata:
  version: "0.1.1"
  arc: "publication"
  gate: "GATE SciFig-Eval"
  constitution: "VIII"
---

# /r.figure — Produce source-grounded editable figures (facts plus provenance), scored by SciFig-Eval.

**Arc:** publication.  **Gate:** GATE SciFig-Eval.  **Constitution:** VIII.

## Does
Produce source-grounded editable figures (facts plus provenance), scored by SciFig-Eval.

## Produces (persistent state)
an editable figure (SVG/PDF/draw.io) and an eval report.

## Binding (how, on OpenResearch + the Obsidian wiki)
SciFig MCP at mcp.scifig.ai/mcp (see mcp.json) or the local scifig-figure skill E173; the figure must carry facts and provenance.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
