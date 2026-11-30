---
name: r-write
description: "Publication arc, phase /r.write. Write sections grounded in the citation_map and the figure info. Gate: none. Trigger on /r.write, and when the workflow reaches this phase."
metadata:
  version: "0.1.2"
  arc: "publication"
  gate: "none"
  constitution: "II"
---

# /r.write — Write sections grounded in the citation_map and the figure info.

**Arc:** publication.  **Gate:** none.  **Constitution:** II.

## Does
Write sections grounded in the citation_map and the figure info.

## Produces (persistent state)
a draft manuscript.

## Binding (how, on OpenResearch + the Obsidian wiki)
PaperOrchestra SectionWriting E172; every number traces to a run id or code line.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
