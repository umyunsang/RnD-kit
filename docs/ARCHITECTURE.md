# RnD-kit architecture — field-independent core + swappable adapters

The methodology is field-agnostic; a field or stack is an **adapter**, selected in
`rnd.toml`. The core never imports an adapter. This is the shape the benchmarked
SOTA already uses, and each core piece is grounded in a specific result.

```
rnd.toml  ──selects──►  adapters/                         core/            (never imports an adapter)
  [state]  obsidian ─────► adapters/obsidian.py  ─records─► core/status.py   status machine + frontier + gaps
  [citation] arxiv|doi|pmid ─► adapters/citation.py ─ids──► core/citation.py Reference-F1 (p0_recall gate)
  [execution] orx ────────► adapters/execution_orx.py ───► core/diagnose.py  keep/fail decision
  [reference] command|none ─► adapters/reference.py  (register cited evidence: a Zotero capture tool or a BibTeX writer)
  [vocab]  <registry note> ───────────────────────────────► core/gates.py    artifact/vocab/fires/reflection
                                                            core/ledger.py    evidence-row schema
```

## Why this split (evidence)

| Core piece | What it encodes | SOTA it combines |
| --- | --- | --- |
| `core/status.py` | hypothesis status machine, frontier, stuck-promotion, prereq-gated READY, deferred→BLOCKED | Arbor hypothesis-tree (E159) · YouRA VSA + fix_verification_state (E163, arXiv:2610.01097) |
| `core/citation.py` | Reference-F1 (overall + P0/P1 recall); coverage gate = p0_recall==1.0 (P0 frozen before search) | PaperOrchestra autoraters (E172, arXiv:2604.05018) |
| `core/diagnose.py` | keep / rerun / ask for a finished run; governance failure ≠ experiment failure; dead intervention = implementation error | Governed ML Experimentation (arXiv:2611.23678) · ProbeAgent (arXiv:2611.26897) · EpiCompass error 4 (E161, arXiv:2611.25214) |
| `core/gates.py` | filled artifact, graph coherence, reflection-behind-every-non-supported-verdict, registered vocab, fired intervention | YouRA phase_output_verifier (E163) · pre-registration checklist (E160) |
| `core/ledger.py` | evidence-row schema, validated at write | ProbeAgent (a checker that accepts malformed input gives misleading results, arXiv:2611.26897) |
| **adapters/** | the only field/stack coupling | Agent Skills + Agent Plugins open standard: one standard, 177 skills across bio/chem/astro (E166, K-Dense) · "the same contract applied unchanged" across tasks (arXiv:2611.23678) |

## Verification (same core, two fields)
- `core/status.py` on the live SmartX graph via the obsidian adapter → frontier
  `A1, L-02, L-03, P-H1b`, deferred/superseded parked as BLOCKED (unchanged by the refactor).
- `core/citation.py`: arXiv scheme on the real P-H1b note → p0_recall 1.0; DOI scheme
  on a cell-biology note (10.1038/…, 10.1016/…) → f1 1.0, and a missing must-have DOI
  fires the gate. `[citation].scheme` changes identifier extraction and scoring; registration follows
  `[reference]`, which must point at a registrar for the same scheme and project.
- `tests/test_core.py` runs the status machine, Reference-F1 (arxiv/doi/pmid),
  keep/fail diagnosis, the ledger schema, and the obsidian adapter with **English**
  folder names — proving the Korean folders and arXiv ids were parameters, not code.

## To move RnD-kit to another field/stack
Edit `rnd.toml`: point `[state]` at the note store and its folders, set
`[citation].scheme`, select `[execution]`, give `[vocab].path`, and configure `[reference]`
(`register_argv` with `{ids}`/`{project}`, run without a shell; verify one id round trip with
`rnd register --project <p> --ids <id>` before relying on it). P0 recall is a coverage check only:
identifier resolution, version/retraction status and passage-level support are checked in /r.litreview. Write a new
`adapters/<x>.py` only for a genuinely new store or engine (implement the
`adapters/base.py` Protocols). The `core/` never changes.
