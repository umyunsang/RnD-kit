# Verdict template (/r.verify + /r.backprop)

Append to the hypothesis note's "판단 이력" and add ledger rows. Judge against the
FROZEN rule ONLY. Do not invent a new criterion to rescue a result (Constitution
II). Guard the four discovery errors (E161).

## 1. Judge against the frozen rule
- Restate the frozen judgment rule verbatim from the spec.
- Compute the primary metric on held-out evidence, evaluated once (Constitution V).
- Verdict: **supported** | **refuted** | **inconclusive** | **gray-band**.
  - supported: the rule's support condition is met.
  - refuted: the falsifier fired.
  - inconclusive: neither — not enough signal; say so, do not narrate as a win.
  - gray-band: the pre-committed null/ambiguous branch.

## 2. Guard the four discovery errors (E161)
- **Grounding**: is every claim backed by the run's own data (a RUN/JSON ledger row,
  log line read, not status)? Remove any claim the data does not support.
- **Exploration**: was the hypothesis space too narrow? note the untested directions.
- **Cognitive**: does any evidence conflict with a belief I am keeping? If so, revise
  the belief, do not retain it.
- **Implementation**: was the idea implemented correctly (unit tests, the steer/label
  actually fired)? A null from a dead intervention is an implementation error, not a
  refutation of the hypothesis — fix and re-run as a child (see P1 → P1b).

## 3. Record (evidence-linked)
- Ledger: a `RUN` row (run id + the COMPLETE log line) and `JSON` rows (metric keys).
- Wiki: set `verdict:` and append a dated "판단 이력" line with the decisive numbers.
- Stats: report the pre-registered test (Fisher/McNemar/bootstrap) and the CI; a small
  sample is a limitation, stated, not hidden.

## 4. Backpropagate (E159) + update epistemic state (E161)
- Distill ONE reusable insight; write it to the parent direction note and, if general,
  a skill note (so future `/r.predict` and `/r.specify` use it).
- Update the belief state (this hypothesis) and the exploration state (which gaps
  remain) in the question note's open directions.

## 5. Decide (/r.iterate)
- **refine**: the method was wrong, the hypothesis still open → child node, fixed method.
- **descend**: a clear win → promote to parent for the next round.
- **branch**: a co-equal alternative → sibling.
- **stop**: goal met, or the direction is exhausted (record why).
