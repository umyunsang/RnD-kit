---
# Structured failure lesson, filled at /r.reflect when a run is refuted, inconclusive, gray_band or failed.
# Stored as a `decision` note (the vocabulary has no reflection kind; a recovery route is a decision).
# Save with wiki_put_note as wiki/지식/OpenResearch/<project>/판단/<slug>.md. Delete these comment lines when saving.
title: "D-<run id> <one-line symptom> — <recovery route>"
type: note
permalink: autonomous-research/open-research/<project>/pandan/<slug>
record_kind: decision
owner: OpenResearch
project: [<project folder>]
created: '<YYYY-MM-DD>'
updated: '<YYYY-MM-DD>'
origin_chat: <chat id>
status: accepted
summary: "<symptom, diagnosis (confirmed/suspected/unknown) and recovery route in one or two sentences>"
sources:
- "<run IDs, ledger IDs (RUN/FILE/JSON)>"
next_check: "<the smoke or check that will show the recovery works>"
lesson_class: implementation   # implementation | exploration | grounding | cognitive
diagnosis: suspected           # confirmed | suspected | unknown
recovery_route: refine         # refine -> /r.iterate refine (child, fixed method) | redesign -> /r.iterate branch (new hypothesis) | reset -> /r.iterate stop + /r.question | stop -> /r.iterate stop (direction closed)
---

# D-<run id> <symptom> — <recovery route>

## 결정 내용
- **복구 경로 = <refine | redesign | reset | stop>.** <what changes in the child, and what does not>.
- The parent's verdict is NOT changed (Constitution II); a corrected metric enters only as the child's new frozen rule.

## 변경 이유 — 증상·진단·분류·증거
- **증상 (symptom):** <observed metric / dead intervention / drift> (<ledger or run ids>).
- **원인 진단 (diagnosis):** <confirmed | suspected | unknown>: <what the code and logs show, file:line> (<ids>). Remaining competing causes: <…>; the check that would separate them: <…>.
- **정정 (corrections):** <any earlier premise that turned out wrong, as `정정: old → new`>.
- **분류 (class):** <implementation | exploration | grounding | cognitive> — <why>.

## 다음 확인
- <the smoke that proves the fix engages, e.g. `rnd check --hyp <note> --mirror <mirror> --log <log> --fires '<signature>'`>.

## Relations
- addresses [[wiki/지식/OpenResearch/<project>/질문/<question note>.md]]
- based_on [[wiki/지식/OpenResearch/<project>/실험/ORX/<experiment mirror>.md]]
- informs [[wiki/지식/OpenResearch/<project>/가설/<hypothesis note>.md]]
