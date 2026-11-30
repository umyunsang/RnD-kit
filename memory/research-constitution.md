# Research Constitution (OpenResearch Spec-Kit v1)

Non-negotiable principles for autonomous long-horizon R&D in this project. Every
phase of the workflow (`research-workflow.md`) enforces one or more of these. The
LLM wiki graph is the authoritative, persistent research state; the Git/orx tree
is the executable state. Grounded in SOTA autonomous-research practice: Arbor
hypothesis-tree refinement (E159), the pre-registration-repair checklist (E160),
EpiCompass audited epistemic exploration (E161), and JANUS predict-verify-evolve
(E162).

## I. Falsifiability before execution
No experiment node is created, and no run is launched, until a **hypothesis spec**
exists with: a claim, its mechanism, a **pre-registered judgment rule**, an explicit
**falsifier**, and at least one **competing explanation** that the design separates.
A hypothesis that no result could refute is not admitted.

## II. Pre-registration is frozen; the red line
The judgment rule, its thresholds, the metric, and the scoring are **frozen before
data** and recorded in the wiki hypothesis note. They are **never** changed after
data exist (the red line, E160). Repairs to the *vehicle* (code defects, infeasible
parameters) are allowed but are logged as classified patches (§ Checklist item 9),
never as criteria changes. Exploratory analyses are labelled exploratory.

## III. Evidence-linked, graph-first
Every claim links to an evidence-ledger ID (RUN/JSON/CODE/FILE/PAPER). Every
experiment node links to the hypothesis it tests (`tests [[hypothesis]]`) in the
wiki graph **before** it runs. An experiment with no hypothesis is a pipeline gap,
not research. A new session re-grounds from the wiki graph (Observe), not from the
conversation.

## IV. One decision per node; stacked-bush tree
A node tests one hypothesis with one change. Co-equal options are siblings (a bush);
a resolved decision's winner is the parent of the next round (descend). The tree is
the search frontier, the memory of attempts, and the audit trail at once (E159).

## V. Dev/test discipline and held-out admission
Exploratory search uses development evidence; a result is **admitted** only when it
holds on held-out evidence, evaluated **once** per candidate (counter-enforced). A
gain that only holds on the exploration signal is not a result (E159, E160 item 4).

## VI. Negative results are results
Failure branches and gray-band outcomes are pre-committed and reported honestly; a
gray band is never narrated as a win (E160 item 3). A refuted hypothesis is recorded
as refuted with its diagnosis; the insight is propagated so the direction is not
re-tried (E159 backpropagation).

## VII. Predict before you execute
Before launching, forecast the likely outcome and the expected epistemic gain. If
the gain is low or the design is confounded, refine or prune **without running**
(E162). Experiments are expensive; the cheapest refutation is on paper.

## VIII. Independent, evidence-grounded verification
The result is judged against the frozen rule by an **independent** check, not by the
agent's or the system's self-report. Guard the four discovery errors (E161): claims
unsupported by the data (grounding), a too-narrow hypothesis space (exploration),
failure to revise a belief against conflicting evidence (cognitive), and a sound
idea implemented wrong (implementation).

## IX. Equal-budget controls
Every intervention arm is compared against a baseline/control arm under the **same
budget** (same trials, same time, same target) so a difference is attributable to
the change, not the budget (E160 item 5).

---

## Pre-registration checklist (frozen before data; E160)
Applied at `/research.specify` and audited at `/research.analyze`:

1. **Freeze criteria before data** — numbered judgment rule, thresholds, result
   branches; no post-hoc additions/edits; exploratory analyses labelled.
2. **Append-only changelog** — every protocol change is a dated patch appended after
   prior entries, declaring its effect on collected data ("none" + reason, or a
   re-runnable non-impact check).
3. **Negative-result clauses** — failure/gray-band branches pre-committed; gray bands
   not narrated as wins.
4. **Leakage discipline** — held-out evidence built by separate code; evaluated once
   per arm (counter-enforced); no module can read ground-truth it should not.
5. **Equal-budget control** — a baseline/control arm at the same budget as each
   intervention.
6. **Log every rejection** — sandbox, parse, harness, and invalid-trial failures are
   recorded verbatim, not silently dropped.
7. **Three-state verifiers** — a property that cannot be evaluated returns *uncertain*,
   never a silent pass.
8. **Smoke runs are not data** — a pre-experiment trial whose purpose is to expose
   defects is discarded by rule; finding a defect there costs a discarded smoke run.
9. **Classify every patch** — environmental / feasibility / correctness × pre-data /
   post-data, in the changelog entry itself.

## Defect classes (spend review budget inversely to audibility; E160)
- **Environmental** — crashes at a boundary (loud; low detection cost; recoverable).
- **Feasibility** — a structurally degenerate parameter regime; a zero/flat result
  that could be misread as a finding. One smoke run exposes it.
- **Correctness** — silent measurement corruption: the code succeeds and produces
  plausible numbers that are wrong. Only design review / idempotency discipline /
  a smoke-test symptom catches it. **Review these hardest.**
