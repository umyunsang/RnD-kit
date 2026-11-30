# RnD-kit 🧪 — spec-driven, phase-gated autonomous R&D

RnD-kit turns an ad-hoc "pick a problem → run experiments" loop into a **gated,
hypothesis-first pipeline** that an LLM agent can run over long horizons, using an
**Obsidian LLM wiki** as persistent state and **OpenResearch** as the execution
engine. Every experiment is preceded by a *frozen, falsifiable* hypothesis and
followed by *independent* verification; failures are remembered as structured
lessons; the publication arc is gated by *measurable* checks (citation Reference-F1,
SciFig-Eval, an adversarial panel with a verification pass).

It is benchmarked from five agent-research systems plus Google's PaperOrchestra and
SciFig — the load-bearing mechanisms were read at the function level and ported to
runnable scripts (see `memory/` for provenance).

## Install (both paths; all dependencies included)

**A. CLI (spec-kit style, portable).** Installs `rnd` and every dependency:
```bash
uv tool install git+https://github.com/openresearch/RnD-kit      # or: pipx install rnd-kit
rnd doctor                 # verifies deps + assets
rnd init path/to/project   # drops /r.* commands + skills + constitution into the project
```

**B. Claude Code plugin.**
```
/plugin marketplace add openresearch/RnD-kit
/plugin install rnd-kit
```

Both carry the same portable `skills/` tree (Agent Skills spec) and `commands/`.
The gate scripts (`scripts/r_gate.py`, `r_state.py`, `r_citation_f1.py`) are
**stdlib-only**, so they run anywhere; `pyyaml` and `requests` are declared
dependencies that power the richer paths (robust frontmatter, Semantic-Scholar
id-matching) and are installed automatically.

## The two arcs

```
RESEARCH ARC:     /r.observe → /r.question → /r.specify(A) → /r.clarify(B) → /r.plan
  → /r.predict(C) → /r.tasks → /r.analyze(D) → /r.run(E) → /r.verify → /r.reflect
  → /r.backprop → /r.iterate
PUBLICATION ARC:  /r.outline → /r.litreview → /r.write → /r.figure → /r.refine
  → /r.review → /r.revise → /r.finalize
```
A phase may not start until the previous **gate** passes. The gates are the rigor.

## The gates, concretely
- **GATE A–E (research):** falsifiable spec, feasible+clean, worth-running
  (predict-before-execute), cross-artifact consistency (`r_gate.py`: the mirror
  `tests` its hypothesis → graph gap 0; a non-supported verdict must carry a
  reflection), harness healthy.
- **Citation integrity (`r_citation_f1.py`):** Reference-F1; the gate is
  `p0_recall == 1.0` — every must-have citation present (PaperOrchestra).
- **SciFig-Eval (`/r.figure`):** figures are source-grounded (facts + provenance)
  and scored (SciFig).
- **Independent review (`/r.verify`, `/r.review`):** judged/reviewed by a model
  that did **not** run the experiment (the `delegate` tool), then a verification
  pass prunes unsupported findings. `/r.review` is explicit-invocation only.

## Long-horizon memory
The wiki graph is the state. On a new session, `/r.observe` (via `r_state.py`)
re-derives the status machine `{READY, IN_PROGRESS, VALIDATED, FAILED, BLOCKED}`
and the open frontier from the graph — not from the chat history.

## Layout
`skills/` (one narrow skill per phase) · `commands/` (thin dispatchers) ·
`scripts/` (the verified, stdlib-only gates) · `memory/` (constitution + workflow +
design provenance) · `templates/` · `tests/` (repo-level) · `.claude-plugin/` +
`plugin.json` (Claude Code + Agent Plugins manifests) · `mcp.json` (optional SciFig).

Apache-2.0. Not an officially supported product.
