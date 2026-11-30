---
# Template for a FROZEN hypothesis spec (wiki hypothesis note). Fill every field
# at /r.specify, BEFORE creating the experiment node. The judgment rule and metric
# are frozen here and never change after data exist (Constitution II, the red line).
title: "<H-id> <one-line falsifiable claim>"
type: note
permalink: autonomous-research/open-research/<project>/gaseol/<slug>
record_kind: hypothesis
status: active
review_status: partial
created: '<YYYY-MM-DD>'
updated: '<YYYY-MM-DD>'
project: [<Project>]
owner: OpenResearch
origin_chat: <chat id>
summary: "<claim + the frozen judgment rule in one or two sentences>"
sources:
- "<design doc section>"
- "<evidence-ledger.tsv IDs: prior evidence>"
verdict: inconclusive            # inconclusive | supported | refuted  (set only at /r.verify)
next_action: "<the next experiment / gap to close>"
hypothesis_id: <H-id>
track: active
epistemic_mode: confirmatory     # confirmatory | exploratory
valid_from: '<YYYY-MM-DD>'
validity_scope: "<code@commit · model · window · conditions · environment>"
---

# <H-id> <claim>

## 질문과 가설 (claim + mechanism)
- 가설: <the falsifiable claim — what change produces what measurable effect, and why (mechanism)>.
- 대상·조건: <code@commit, the ONE change, model, window, target, trials × seconds, flags>.
- 범위 밖: <what this does NOT claim>.

## 지지와 반대 근거 (prior evidence)
- 실측: <internal evidence with ledger IDs>.
- 문헌: <SOTA papers, passage-level with page cites>.
- 경쟁 설명 (Constitution I): <>= 1 competing explanation and how the design separates it>.

## 구별 가능한 예측과 반증 (frozen — the red line)
- **1차 지표**: <primary metric; dev vs held-out (Constitution V)>.
- **판정 규칙 (실행 전 고정)**: <numbered, thresholded rule — exactly what counts as support>.
- **반증 조건**: <what result refutes it>.
- **회색대 조항 (Constitution VI)**: <the gray-band / null branch, pre-committed; not narrated as a win>.
- **동일예산 대조 (Constitution IX)**: <the control arm at the same budget>.
- **한계**: <sample size, confounds, un-fixed seeds>.

## 예측 (/r.predict, JANUS E162) — before running
- 예상 결과: <forecast>. 예상 인식 이득: <belief move / explanation separated / direction opened>.
- 실행 가치: <run | prune | refine, with reason>.

## 판단 이력 (append-only; Constitution II item 2)
- <YYYY-MM-DD>: <verdict + the run id + the decisive numbers + classified patches, if any>.

## 다음 확인
- <the next check / child hypothesis>.

## Relations
- addresses [[<question note>]]
- builds_on [[<parent hypothesis>]]
- (the experiment mirror adds: `tests [[this note]]` BEFORE it runs)
