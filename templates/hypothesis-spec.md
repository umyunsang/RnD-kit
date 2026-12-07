---
# FROZEN hypothesis spec (wiki hypothesis note).
# Save with wiki_put_note as wiki/지식/OpenResearch/<project>/가설/<slug>.md (expected_revision "new").
# Who fills what: /r.specify fills everything except 예측, 실험 계획 and 판단 이력; /r.clarify may change a frozen
# field only before any confirmatory data, as a dated changelog line; /r.plan writes 실험 계획; /r.predict writes 예측;
# /r.verify sets verdict and appends to 판단 이력. Frozen fields never change after data exist (Constitution II); /r.analyze
# copies them verbatim into the ORX brief, and /r.verify compares the two.
# permalink is an alias, not the file path. Delete these comment lines when saving.
title: "<H-id> <one-line falsifiable claim>"
type: note
permalink: autonomous-research/open-research/<project>/gaseol/<slug>
record_kind: hypothesis
status: active
review_status: partial
created: '<YYYY-MM-DD>'
updated: '<YYYY-MM-DD>'
project: [<project folder: SmartX | SmartXK | H1-27>]
owner: OpenResearch
origin_chat: <chat id>
summary: "<claim + the frozen judgment rule in one or two sentences>"
sources:
- "<evidence IDs (E##/W##, run IDs) and paper notes this rests on>"
verdict: pending                 # pending until /r.verify; then supported | refuted | inconclusive | gray_band (pruned: never run)
next_action: "<the next phase or check>"
hypothesis_id: <H-id>
track: active
epistemic_mode: confirmatory     # confirmatory | exploratory (exploratory results are never `supported`)
valid_from: '<YYYY-MM-DD>'
validity_scope: "<model · data/window · conditions · environment the claim covers>"
---

# <H-id> <claim>

## 질문과 가설 (claim + mechanism)
- 가설: <the falsifiable claim — what change produces what measurable effect, and why (mechanism)>.
- 대상·조건: <the ONE change, model, data or window, target, budget, flags>.
- 범위 밖: <what this does NOT claim>.

## 지지와 반대 근거 (prior evidence)
- 실측: <internal evidence with ledger IDs / run IDs>.
- 문헌: <claim → paper note [[wiki/지식/OpenResearch/문헌/<key>]] · arXiv/DOI/PMID · version read · page/section/table · correction/retraction checked (date)>.
- 반대 근거: <evidence against, with locators>.
- 경쟁 설명 (Constitution I): <at least one competing explanation and how the design separates it>.

## 구별 가능한 예측과 반증 (frozen before data — the red line)
- **1차 지표·추정 대상**: <primary metric, its exact definition and aggregation; the estimand (e.g. paired difference in success rate)>.
- **분석 단위·분할**: <unit (task, episode, seed — seeds are independent samples only when the unit is the seed); development split ID/hash (tuning, smoke) vs held-out split ID/hash (opened once per sealed candidate family, Constitution V); earlier access to this held-out split by this family (see the question note's access log): none | <list>>.
- **통계 분석 계획 (Constitution X)**: <test (e.g. exact McNemar / paired bootstrap / Fisher), alpha, interval method, minimum effect of interest, sample size or seed count with its justification (power or interval width), stopping rule, exclusion rules, multiplicity rule when several claims are tested>.
- **판정 규칙**: support when <…>; refute when <… (for a null: the interval excludes the minimum effect of interest)>; gray band when <…>; inconclusive otherwise; invalid run (no verdict) when <manipulation check fails / harness error / deviation from the manifest / held-out reuse>. The branches must not overlap.
- **조작 점검 (manipulation check)**: <the signature that proves the intervention acted, and the positive/negative fixtures>.
- **동일 예산 대조 (Constitution IX)**: <the control arm and the shared budget unit; how retries count>.
- **재현 조건 (Constitution XI)**: <code commit, lockfile, data version/hash, model snapshot + decoding, seed list per arm, hardware>.
- **한계**: <residual confounds, nondeterminism, sample size>.

## 명확화 기록 (/r.clarify; dated, before any confirmatory data)
- <YYYY-MM-DD>: <check and result on development/synthetic data; any frozen-field change with its reason>.

## 실험 계획 (/r.plan; draft brief)
- <parent node, the ONE change, control arm, instrumentation, budget>.

## 예측 (/r.predict) — before running
- 예상 결과: <forecast with probability>. 예상 인식 이득: <belief move / explanation separated>.
- 실행 가치: <run | prune | refine, with reason>.

## 판단 이력 (append-only)
- <YYYY-MM-DD>: <verdict | invalid run> · [[<result note>]] · runs <ids> · <effect, interval> · verifier <model> · patches/deviations <classified, if any>.
- <YYYY-MM-DD>: 결정(/r.iterate): <refine | descend | branch | stop> → [[<decision or reflection note>]].

## 다음 확인
- <the next check / child hypothesis>.

## Relations
- addresses [[wiki/지식/OpenResearch/<project>/질문/<question note>.md]]
<!-- Add only when there is a parent hypothesis: - builds_on [[wiki/지식/OpenResearch/<project>/가설/<parent>.md]] -->
<!-- The experiment links here from its mirror (실험/ORX/…, section 해석과 연결) with `tests`, added in /r.tasks. -->
