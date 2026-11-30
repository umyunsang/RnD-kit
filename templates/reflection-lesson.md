---
# A STRUCTURED failure lesson (YouRA Stateful Reflection), filled at /r.reflect when a
# run is refuted / failed / inconclusive. Stored as a `decision` note: the OpenResearch
# vocabulary registry has no separate reflection kind, and a recovery route IS a
# decision. Use only registered relations (check with `rnd check --vocab`).
title: "D-<run id> <one-line symptom> — <recovery route>"
type: note
permalink: autonomous-research/open-research/<project>/pandan/<slug>
record_kind: decision
owner: OpenResearch
project: [<Project>]
created: '<YYYY-MM-DD>'
updated: '<YYYY-MM-DD>'
status: accepted
next_check: "<the smoke / check that will show the recovery works>"
lesson_class: implementation   # implementation | exploration | grounding | cognitive  (EpiCompass E161)
recovery_route: refine         # refine (bounded repair) | redesign (new hypothesis) | reset (re-scope)
---

# D-<run id> <symptom> — <recovery route>

## 결정 내용
- **복구 경로 = <refine | redesign | reset>.** <what changes in the child, and what does not>.
- The parent's verdict is NOT changed (Constitution II); a corrected metric enters only as the child's new frozen rule.

## 변경 이유 (Rationale) — 증상·근본 원인·분류·증거
- **증상 (symptom):** <observed metric / dead intervention / drift> (<ledger ids>).
- **근본 원인 (root cause):** <read from the code and logs, with file:line> (<ledger ids>).
- **정정 (corrections):** <any earlier premise that turned out wrong>.
- **분류 (class):** <implementation | exploration | grounding | cognitive> — <why>.

## 다음 확인
- <the smoke that proves the fix engages, e.g. `rnd check --log <log> --fires '<signature>'`>.

## Relations
- addresses [[<question note>]]
- based_on [[<experiment mirror>]]
- informs [[<hypothesis note>]]
