# Verdict procedure (/r.verify)

Judge against the FROZEN rule only. Never invent a criterion to rescue a result (Constitution II). The phases after
the verdict (/r.reflect, /r.backprop, /r.iterate) have their own skills; this file ends with the hand-off.

## 1. Independent verifier (Constitution VIII)
- The verdict comes from a model of a different provider than the one that ran the experiment, delegated through
  ORX (`orx skill orx-agent-delegation`). Give it the frozen spec, the raw outputs and the scoring code, not the
  runner's summary. Record `runner_model` and `verifier_model`.
- Without an independent verifier the verdict stays `pending` (provisional), however clear the numbers look.

## 2. Judge against the frozen rule
- Quote the frozen judgment rule verbatim from the spec; check the spec's revision equals the freeze anchor
  recorded at /r.analyze.
- Recompute the primary statistic from raw outputs on the held-out data, evaluated once (Constitution V), with the
  pre-registered test and interval (Constitution X). Report the effect size, interval, n / seeds and exclusions.
- Check the manipulation first: `rnd check --hyp <note> --mirror <mirror> --log <run log> --fires '<signature>'`.
  If the intervention did not act, the run is invalid (implementation error), not a refutation.
- Verdict (`verdict:` field values):
  - `supported` — the support condition holds (never for `epistemic_mode: exploratory`).
  - `refuted` — the frozen falsifier fired; for a null result the interval excludes the claimed effect.
  - `inconclusive` — neither: too little signal. Say so; do not narrate it as a win.
  - `gray_band` — the pre-committed ambiguous branch.

## 3. Guard the four discovery errors
- **Grounding**: every claim is backed by this run's data (a RUN/JSON ledger row, a log line read, not a status).
- **Exploration**: the hypothesis space was not too narrow; note untested directions.
- **Cognitive**: evidence that conflicts with a belief revises the belief.
- **Implementation**: the idea was implemented as specified (unit tests, the manipulation check).

## 4. Record (evidence-linked)
- Experiment node first (where the user reads progress): append `## 결과` with `orx exp desc <id>` — verdict,
  decisive numbers with run IDs, verifier model, next move — and set the view headline; then `rnd check ... --orx-exp <id>`.
- Result note (`record_kind: result`) under `wiki/지식/OpenResearch/<project>/결과/` with the verdict, run IDs,
  effect and interval, spec revision, both models, and
  `- supports|refutes|inconclusive_for [[<hypothesis>]]` and `- reports_on [[<experiment mirror>]]` under `## Relations`.
- Hypothesis note: set `verdict:` and append a dated 판단 이력 line linking the result note (revision-checked write).
- Ledger: `rnd ledger append` with a RUN row (run id + a pointer to the log line) and JSON rows (metric path=value).
  Store pointers and short redacted excerpts, never full raw logs: they can carry secrets or injected text.

## 5. Hand-off
- Verdict `refuted`, `inconclusive`, `gray_band`, or an invalid run → /r.reflect, then /r.backprop, then /r.iterate.
- Verdict `supported` → /r.backprop, then /r.iterate.
- /r.iterate closes the loop with a 판단 이력 line `결정(/r.iterate): <refine|descend|branch|stop> → [[<decision note>]]`;
  `rnd check` refuses a non-supported verdict without it.
