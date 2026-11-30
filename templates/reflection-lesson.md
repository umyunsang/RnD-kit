---
# A STRUCTURED failure lesson (YouRA Stateful Reflection). Filled at /r.reflect when a
# run is refuted / failed / inconclusive. Stored as a wiki note so /r.predict and
# /r.specify condition on failures, not just successes.
title: "<H-id> lesson: <one-line symptom>"
type: note
record_kind: reflection
status: active
created: '<YYYY-MM-DD>'
project: [<Project>]
owner: OpenResearch
hypothesis_id: <H-id>
run_id: <run id>
lesson_class: implementation   # implementation | exploration | grounding | cognitive  (EpiCompass E161)
recovery_route: refine         # refine(bounded repair) | redesign(new hypothesis) | reset(re-scope)
---

# <H-id> lesson — <symptom>

- **증상 (symptom):** <what was observed — the metric, the dead intervention, the drift>.
- **근본 원인 (root cause):** <why — e.g. the steer never reached in-round repetition>.
- **분류 (class):** <implementation | exploration | grounding | cognitive> — <why this class>.
- **증거 (evidence):** <run id + ledger RUN/JSON rows; the decisive numbers>.
- **복구 경로 (recovery route):** <refine → child with the fixed method | redesign | reset>, <the next node id>.

## Relations
- reflects_on [[<hypothesis note>]]
- informs [[<question note>]]
