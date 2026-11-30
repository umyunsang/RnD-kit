---
name: r-review
description: "Publication arc, phase /r.review. Explicit invocation only. Run an adversarial panel (devils-advocate, methodology, domain) via independent delegates, then a verification pass that removes wrong or marginal findings before they are written. Gate: none. Trigger on /r.review, and when the workflow reaches this phase."
metadata:
  version: "0.2.1"
  arc: "publication"
  gate: "none"
  constitution: "VIII"
  disable-model-invocation: true
---

# /r.review — Explicit invocation only. Run an adversarial panel (devils-advocate, methodology, domain) via independent delegates, then a verification pass that removes wrong or marginal findings before they are written.

**Arc:** publication.  **Gate:** none.  **Constitution:** VIII.

## Does
Explicit invocation only. Run an adversarial panel (devils-advocate, methodology, domain) via independent delegates, then a verification pass that removes wrong or marginal findings before they are written.

## Produces (persistent state)
a structured referee report.

## Binding (how, on OpenResearch + the Obsidian wiki)
claesbackman verify-before-report E167 and the academic 5-seat panel E164; use the delegate tool for independent reviewers.

## Rule
A phase may not start until the previous gate passes; the gate is the rigor. Leave
the wiki graph coherent (every experiment `tests` a frozen hypothesis) for the
next session. Read `research-constitution.md` and `research-workflow.md` for the full gate
definitions: `.rnd-kit/memory/` in a project set up with `rnd init`, otherwise
the copies bundled with the CLI (`rnd where` prints their paths). Templates live
beside them (`.rnd-kit/templates/` or `rnd where`).
