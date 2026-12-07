# RnD-kit 🧪 — spec-driven, phase-gated autonomous R&D

RnD-kit turns an ad-hoc "pick a problem → run experiments" loop into a **gated,
hypothesis-first pipeline** that an LLM agent can run over long horizons, using an
**Obsidian LLM wiki** as persistent state and **OpenResearch** as the execution
engine. Every experiment is preceded by a *frozen, falsifiable* hypothesis and
followed by *independent* verification; failures are remembered as structured
lessons; the publication arc is gated by *measurable* checks (citation coverage plus
passage-level verification, figure provenance, an adversarial panel with a verification pass).

It is benchmarked from five agent-research systems plus Google's PaperOrchestra and
SciFig — the load-bearing mechanisms were read at the function level and ported to
runnable scripts (see `memory/` for provenance).

## Install (both paths; all dependencies included)

**A. CLI (spec-kit style, portable).** Installs `rnd` and every dependency:
```bash
uv tool install git+https://github.com/umyunsang/RnD-kit      # or: pipx install rnd-kit
rnd doctor                 # verifies deps + assets
rnd init path/to/project   # drops /r.* commands + skills + constitution into the project
```

**B. Claude Code plugin.**
```
/plugin marketplace add umyunsang/RnD-kit
/plugin install rnd-kit
```

Both carry the same portable `skills/` tree (Agent Skills spec) and `commands/`.
The gates run through the CLI (`rnd check`, `rnd citation`, `rnd ledger`, `rnd observe`); the
scripts behind them are **stdlib-only**, so they run anywhere. `pyyaml` and `requests` are declared
dependencies for the richer paths and are installed automatically. The phase skills and commands are
generated from one table: edit `scripts/gen_phase_docs.py`, run it, and `pytest` checks they agree.

## The two arcs

```
RESEARCH ARC:     /r.observe → /r.question → /r.specify(A) → /r.clarify(B) → /r.plan
  → /r.predict(C) → /r.tasks → /r.analyze(D) → /r.run(E) → /r.verify
  → [/r.reflect when not supported] → /r.backprop → /r.iterate
PUBLICATION ARC:  /r.outline → (/r.litreview ∥ /r.figure) → /r.write → /r.refine(2.5)
  → /r.review → /r.revise → /r.finalize(4.5)
```
A phase may not start until the previous **gate** passes; a failed gate sends the work back to the
phase that can fix it. The gates are the rigor.

## The gates, concretely
- **GATE A–E (research):** falsifiable spec, feasible+clean, worth-running
  (predict-before-execute), cross-artifact consistency (`rnd check`: the mirror
  `tests` its hypothesis → graph gap 0; a non-supported verdict must carry a
  reflection), harness healthy (the intervention fires on a positive fixture only).
- **Frozen statistics:** the spec fixes the test, interval, minimum effect, sample size or
  seeds, stopping and multiplicity rules before data (Constitution X).
- **Citation integrity (`rnd citation`):** P0 must-cites frozen before search and all present
  (`p0_recall == 1.0`), plus every citation resolved, version/retraction-checked and supported by
  its passage.
- **Figure provenance (`/r.figure`):** every figure regenerates from raw outputs and carries a
  provenance record; an external scorer such as SciFig-Eval is optional.
- **Independent verification (`/r.verify`, `/r.refine`, `/r.review`):** a model of a different
  provider that did **not** run or write the work, delegated through ORX; a verification pass
  prunes unsupported findings. `/r.review` is explicit-invocation only.

## Long-horizon memory
The wiki graph is the state. On a new session, `/r.observe` (`rnd observe`)
re-derives the status machine `{READY, IN_PROGRESS, VALIDATED, FAILED, BLOCKED}`
and the open frontier from the graph — not from the chat history.

## Layout
`skills/` (one narrow skill per phase) · `commands/` (thin dispatchers) ·
`scripts/` (the verified, stdlib-only gates) · `memory/` (constitution + workflow +
design provenance) · `templates/` · `tests/` (repo-level) · `.claude-plugin/` +
`plugin.json` (Claude Code + Agent Plugins manifests) · `mcp.json` (optional SciFig scorer;
needs `SCIFIG_API_KEY` and consent to send figure data off the machine).

Apache-2.0. Not an officially supported product.
