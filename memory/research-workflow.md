# Research Workflow (RnD-kit 0.3)

A spec-driven, phase-gated workflow for autonomous long-horizon R&D, modelled on GitHub spec-kit
(constitution → specify → clarify → plan → tasks → analyze → implement) and adapted to
**hypothesis-driven research**. Each phase leaves a durable artifact in the LLM wiki, the ORX experiment
tree or the evidence ledger, so an agent can stop and resume across sessions by re-grounding from the
graph. Read `research-constitution.md` first — the phases enforce it. Each phase is a skill `r-<phase>`
and a slash command `/r.<phase>`; `rnd where` prints where the constitution, this file and the
templates are installed.

## Setting up a project
`rnd init <project dir>` copies the kit (skills, commands, memory, templates, scripts) into the project
and writes `.rnd-kit/rnd.toml` (state, citation, execution, reference adapters). There is no separate
constitution phase: the constitution is this kit's `research-constitution.md`. Start with /r.observe.

## Research arc (state machine)

```
  /r.observe ──► frontier + gaps (re-ground here on every new session; read the graph, not the chat)
       │
       ▼
  /r.question ─► QUESTION note
       │
       ▼
  /r.specify ──► frozen HYPOTHESIS spec (rule, falsifier, competing explanation, stats plan)   [GATE A falsifiable]
       │
       ▼
  /r.clarify ──► de-risked spec on development/synthetic data only                            [GATE B feasible-and-clean]
       │
       ▼
  /r.plan ─────► draft brief in the hypothesis note (no ORX node yet)
       │
       ▼
  /r.predict ──► forecast + expected epistemic gain; prune arms                               [GATE C worth-running]
       │
       ▼
  /r.tasks ────► one ORX node per surviving arm, the ONE change, tests, registered brief, tests-edge
       │
       ▼
  /r.analyze ──► pre-launch audit: spec rule == brief, graph gap 0, control, manifest, held-out sealed  [GATE D consistent]
       │
       ▼
  /r.run ──────► smoke (not data, ± fixtures) → pre-data patches → re-smoke [GATE E harness-healthy] → gated run
       │
       ▼
  /r.verify ───► validity check, then independent verdict vs the FROZEN rule; result note; ledger rows
       │         (no eligible verifier → verdict stays pending; backprop and iterate wait)
       │
       ├── refuted / inconclusive / gray_band / invalid ──► /r.reflect ─► structured failure lesson (decision note)
       ▼                                                        │
  /r.backprop ◄─────────────────────────────────────────────────┘ one insight upward; belief + exploration state
       │
       ▼
  /r.iterate ──► refine (child) | descend (promote) | branch (sibling) | stop ──► next round from /r.specify
```

A phase may not start until the previous gate passes. **A failed gate blocks forward execution:** record
the failure in the hypothesis note, then return to the phase that can resolve it (e.g. GATE B → /r.specify,
GATE D → /r.tasks, GATE E → /r.tasks or /r.clarify), defer the branch, or record a stop decision. Re-run the
dependent gates after any material change.

## Phases, artifacts and tools

| Phase | Does | Artifact | Tools | Constitution |
| --- | --- | --- | --- | --- |
| /r.observe | Re-ground; frontier and gaps | reply summary; gaps closed | `rnd observe`, `orx exp status`, `orx runs`, wiki | III |
| /r.question | Frame a falsifiable question | `record_kind: question` note | wiki, template `question.md` | III |
| /r.specify | Frozen spec incl. statistical plan and manipulation check | `record_kind: hypothesis` note (`verdict: pending`) | template `hypothesis-spec.md`, literature capture, `rnd citation` | I, II, VI, X |
| /r.clarify | Feasibility, base rate, leakage on non-confirmatory data | 명확화 기록 in the spec | project scripts | II, V |
| /r.plan | Parent, ONE change, equal-budget control, instrumentation, manifest | 실험 계획 (draft brief) | `orx skill orx-experiment-tree` | IV, V, IX, XI |
| /r.predict | Forecast + gain; prune | 예측 section; pruned arms recorded | wiki (past lessons) | VII |
| /r.tasks | Create one node per intervention arm (the control is its parent/baseline node), implement, test, register brief, tests-edge once the mirror exists | ORX node, code, brief | `orx create-experiment`, `orx exp desc`, `orx skill orx-create`, `orx skill orx-git` | II, III |
| /r.analyze | Pre-launch audit; frozen snapshot copied into the brief | `rnd check` JSON, frozen snapshot | `rnd check --hyp <note> --mirror <mirror> --vocab <registry>` | II, III, IX |
| /r.run | Smoke with fixtures, pre-data patches, GATE E, gated run | ORX run + raw bundle | `rnd check --hyp <note> --mirror <mirror> --log <log> --fires <regex>`, `orx exp run`, `orx exp wait`, `orx skill orx-compute`, `orx skill orx-experiment-runs` | checklist 6, 8, 9 |
| /r.verify | Validity, then independent verdict vs frozen rule (or invalid run) | node `## 결과`, result note, verdict, ledger rows | ORX delegation (`orx skill orx-agent-delegation`), `orx skill orx-results`, `rnd ledger append` | VI, VIII |
| /r.reflect | Structured failure lesson | `record_kind: decision` note | template `reflection-lesson.md` | VI |
| /r.backprop | One insight upward; belief + exploration state | question/parent notes; proposals for global changes | wiki, `orx exp desc` | VI |
| /r.iterate | refine / descend / branch / stop | 판단 이력 decision line, node next move, stop decision | `rnd check --hyp <note> --mirror <mirror> --orx-exp <id>`, `orx exp archive` | IV |

Wiki writes in every phase go through the `obsidian_wiki` MCP (`wiki_put_note`, revision-checked) under
`wiki/지식/OpenResearch/<project>/`, with typed `## Relations` lines using relations registered in
`연구 그래프 어휘.md`; the `obsidian-research-wiki` and `research-memory` skills hold the conventions.
Global skills and rules are never edited from inside a phase: /r.backprop writes a proposal note instead.

## Publication arc

```
  /r.outline ──► outline.json from verified results only (claim → evidence)
       │
       ├──► /r.litreview ─► references.bib + citation_map.json, P0 frozen first   [GATE citation-integrity]
       └──► /r.figure ────► editable figures + provenance records                [GATE figure-provenance]
       │
       ▼
  /r.write ────► draft + claim_evidence_map.json + draft_meta.json (writer model)
       │
       ▼
  /r.refine ───► refinement by a different model; pre-review integrity check      [GATE integrity-2.5]
       │
       ▼
  /r.review ───► (only on the user's explicit /r.review) 5-seat panel + verification pass
       │
       ▼
  /r.revise ───► response matrix: accept / rebut with evidence / needs a new experiment (→ research arc)
       │
       ▼
  /r.finalize ─► pinned build (ORX LaTeX or `tectonic -X compile`), venue checklist, final checks  [GATE integrity-4.5]
```

Literature comes from the wiki's paper notes, Zotero, alphaXiv and `orx discover` / `orx paper`
(`orx skill orx-lit-review`); every retained paper is verified at passage level and captured (Zotero item
+ canonical paper note). Figures use the `scientific-visualization` and `figworks` skills
(`orx skill orx-figures`); manuscripts use the global LaTeX templates and `orx skill orx-paper`.

## Long-horizon memory: the wiki graph is the state
The context window is not the research state. After any compaction or new session, /r.observe reads the
graph — question → hypotheses (verdicts) → experiment mirrors (results) → result notes → lessons — and
continues from the frontier. One graph plays three roles: **search frontier** (open / validated / pruned
directions), **memory** (reusable evidence from successes and failures), **audit trail** (each change
linked to the hypothesis and evidence that motivated it). Belief and exploration state live in the
hypothesis `verdict` + 판단 이력 and in the question's open directions; /r.backprop updates both, so the
next /r.question and /r.specify are conditioned on the whole graph.

## Mapping to the ORX built-in modules
This kit is the **methodology + gate layer**; ORX's bundled modules (`orx skill <name>`) say how to drive
the CLI: `orx-experiment-tree`, `orx-create`, `orx-git`, `orx-compute`, `orx-experiment-runs`,
`orx-results` (runs, logs, measures), `orx-agent-delegation` (independent verifiers and reviewers),
`orx-lit-review`, `orx-figures`, `orx-paper`, `orx-reports`. The kit says **when**, under **what gate**, and
**what artifact** each phase must leave in the graph.
