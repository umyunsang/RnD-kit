# Research Workflow (OpenResearch Spec-Kit v1)

A spec-driven, phase-gated workflow for autonomous long-horizon R&D, modeled on
GitHub spec-kit (constitution → specify → clarify → plan → tasks → analyze →
implement) and adapted to **hypothesis-driven research**. Each phase produces a
durable artifact in the LLM wiki or evidence ledger (the persistent research
state), so an agent can stop and resume across sessions by re-grounding from the
graph. Read `research-constitution.md` first — the phases enforce it.

SOTA basis: Arbor HTR (E159), pre-registration checklist (E160), EpiCompass
epistemic state + verification (E161), JANUS predict-verify-evolve (E162).

## The state machine

```
            (once per project)
  /r.constitution ─► constitution note
        │
        ▼
  /r.question ──► QUESTION note ◄──────────────── re-ground here on a new session (Observe)
        │                                          (read the wiki graph, not the chat history)
        ▼
  /r.specify ──► HYPOTHESIS spec (frozen rule, falsifier, competing explanations)   [GATE A: falsifiable?]
        │
        ▼
  /r.clarify ──► de-risked spec (metric, feasibility/smoke, leakage, separability)  [GATE B: feasible & clean?]
        │
        ▼
  /r.plan ─────► EXPERIMENT plan: node placement, control arm, instrumentation, the ONE change
        │
        ▼
  /r.predict ──► forecast outcome + expected epistemic gain                          [GATE C: worth running? else prune/refine]
        │
        ▼
  /r.tasks ────► task list: create node, implement, instrument, pre-register brief, tests
        │
        ▼
  /r.analyze ──► cross-artifact audit: spec==brief rule? node tests hypothesis? no drift?  [GATE D: consistent?]
        │
        ▼
  /r.run ──────► orx run (smoke first = not data; then the gated run)               [GATE E: harness healthy, control present]
        │
        ▼
  /r.verify ───► judge vs FROZEN rule only; classify supported/refuted/inconclusive/gray-band; guard 4 errors
        │
        ▼
  /r.backprop ─► distill insight upward; update belief + exploration state; record verdict in wiki + ledger
        │
        ▼
  /r.iterate ──► Decide: refine (method fix → child), descend (promote winner), branch (new sibling), or stop
        └──────────────────────────────────────────► back to /r.specify (next hypothesis)
```

A phase may not start until the previous gate passes. The gates are the rigor.

## Phases (commands) and their artifacts

| Phase | Does | Artifact (persistent state) | orx / wiki primitive | Constitution |
| --- | --- | --- | --- | --- |
| `/r.constitution` | Set research principles + checklist (once) | `research-constitution.md` + governance wiki note | file + wiki `record_kind: governance` | all |
| `/r.question` | Frame a falsifiable question from the objective | wiki **question** note | `record_kind: question` | III |
| `/r.specify` | Write the hypothesis spec: claim, mechanism, prior-evidence IDs, **frozen judgment rule**, **falsifier**, **competing explanations**, metric (dev/test) | wiki **hypothesis** note (frozen) | `record_kind: hypothesis`, `tests` edge target | I, II, VI |
| `/r.clarify` | De-risk: metric unambiguous? parameter regime feasible (smoke)? leakage guarded? competing explanation separable? | spec update + clarify log | note edit | II(4), checklist 4/7/8 |
| `/r.plan` | Experiment plan: tree parent, control arm (equal budget), instrumentation, the ONE code change | orx node description + run **brief** | `orx create-experiment`; brief `decided` | IV, V, IX |
| `/r.predict` | Forecast the likely outcome + expected epistemic gain; prune/refine if low or confounded | prediction block in the spec | note edit | VII |
| `/r.tasks` | Break into tasks: create node, implement change, add instrumentation, write pre-registered brief, unit tests | task list in the plan | — | II, III |
| `/r.analyze` | Audit consistency: frozen rule in spec == brief `decided`? node `tests` the hypothesis? no post-hoc drift? control arm present? | analyze report | ledger check + `orx exp view check` + graph gap=0 | II, III, IX |
| `/r.run` | Smoke run (not data) → fix defects as classified patches → launch the gated run | orx run + raw bundle | `orx exp run`; brief gates | checklist 6/8/9 |
| `/r.verify` | Judge vs the **frozen** rule only; classify supported / refuted / inconclusive / gray-band; guard the 4 discovery errors; log negatives honestly | verdict in hypothesis note + ledger RUN/JSON rows | note `verdict:` + ledger | VI, VIII |
| `/r.backprop` | Distill the insight upward (parent direction, global priors/skills); update belief + exploration state | insight in parent note + skill note | note edits + `orx exp desc` | VI (E159, E161, E162) |
| `/r.iterate` | Decide next move: **refine** (method fix → child), **descend** (promote a winner to parent), **branch** (new sibling), or **stop** | next node or stop record | `orx create-experiment` / archive | IV |

## Long-horizon memory: the wiki graph is the state

Following Arbor (E159): the context window is not the research state. After any
compaction or new session, the agent **Observes** by reading the wiki pipeline
graph — question → hypotheses (with verdicts and beliefs) → experiment mirrors
(with results) → insights — and continues from the frontier. Three roles, one
graph: **search frontier** (which directions are open/validated/pruned),
**memory** (reusable evidence from successes and failures), **audit trail** (each
change linked to the hypothesis and evidence that motivated it).

Belief + exploration state (EpiCompass, E161) live in the hypothesis notes'
`verdict` + "다음 확인" and the question note's open directions: at `/r.backprop`
the agent updates which hypotheses are supported/refuted and which gaps remain, so
`/r.question`/`/r.specify` for the next round are conditioned on the whole graph,
not re-derived.

## Predict-before-execute (JANUS, E162)

`/r.predict` is a real gate: for each planned arm, forecast the outcome and the
epistemic gain (will it separate a competing explanation? move a belief? open a
direction?). Prune arms that are confounded or low-gain **before** spending a run.
Distilled lessons from past verdicts (the insight/skill notes) condition the
forecast, so the system's judgment improves over rounds.

## Mapping to the existing orx skills

This kit is the **methodology + gate layer**. The execution mechanics stay in the
orx skills, invoked within a phase:
- `/r.plan`, `/r.run`, `/r.iterate` → `orx-experiment-tree`, `orx-experiment-runs`,
  `orx-compute`.
- `/r.verify`, `/r.backprop` → `orx-results`, `orx-logs`.
- `/r.question`, `/r.specify`, `/r.backprop` wiki writes → `orx-research-wiki`,
  `research-memory`.
- `/r.specify` prior evidence + `/r.predict` → `orx-lit-review` (retrieve SOTA,
  cite passage-level).
The orx skills say **how** to drive the CLI; this kit says **when** and under
**what gate**, and **what artifact** each phase must leave in the graph.
