"""Field-independent core + adapter-swap tests. These prove the pipeline logic is
not tied to SmartX/arXiv/Obsidian: the status machine, Reference-F1 and keep/fail
diagnosis run on plain records, and a citation scheme or a note-folder language is
a parameter, not code."""
import sys
from pathlib import Path
SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from rnd_kit.core.status import build_state, verdict_to_status
from rnd_kit.core.citation import evaluate_from_data
from rnd_kit.core.diagnose import classify_run_outcome
from rnd_kit.core import ledger
from rnd_kit.adapters import citation as cite

def test_status_machine_field_agnostic():
    hyps = [
        {"id": "A", "verdict": "supported", "prereqs": [], "ran": True, "deferred": False},
        {"id": "B", "verdict": "inconclusive", "prereqs": ["A"], "ran": False, "deferred": False},
        {"id": "C", "verdict": "inconclusive", "prereqs": ["Z"], "ran": False, "deferred": False},
        {"id": "D", "verdict": "inconclusive", "prereqs": [], "ran": False, "deferred": True},
    ]
    exps = [{"id": "e1", "tests": True}, {"id": "e2", "tests": False}]
    st = build_state(hyps, exps)
    assert st["hypotheses"]["A"]["status"] == "VALIDATED"
    assert st["hypotheses"]["B"]["status"] == "READY"       # prereq A is validated
    assert st["hypotheses"]["C"]["status"] == "NOT_STARTED" # prereq Z not validated
    assert st["hypotheses"]["D"]["status"] == "BLOCKED"     # deferred
    assert st["frontier"] == ["B"]
    assert st["gaps"] == ["e2"]

def test_citation_core_scheme_independent():
    norm = cite.get("arxiv").normalize
    r = evaluate_from_data({"2601.00001"}, {"2601.00001"}, set(), norm)
    assert r["p0_recall"] == 1.0 and r["passed_integrity"]

def test_citation_adapters_arxiv_doi_pmid():
    assert cite.get("arxiv").ids_in("see 2611.35039 and arXiv:2610.19439v2") == {"2611.35039", "2610.19439"}
    assert cite.get("doi").ids_in("10.1038/s41592-018-0229-2 and doi:10.1016/j.cell.2021.04.048") == \
        {"10.1038/s41592-018-0229-2", "10.1016/j.cell.2021.04.048"}
    assert cite.get("pmid").ids_in("PMID: 30617339, pmid 33188222") == {"30617339", "33188222"}

def test_keep_fail_diagnosis():
    # downstream governance stage failed but the trials were valid -> keep
    d = classify_run_outcome(trials_valid=True, failing_stage="evidence_export",
                             trial_stage="live_trials", governance_broken=2)
    assert d["decision"] == "keep" and d["run_class"] == "downstream_governance_failure"
    # the intervention never fired -> rerun (implementation error, not a refutation)
    d = classify_run_outcome(trials_valid=True, intervention_fired=False)
    assert d["decision"] == "rerun" and d["run_class"] == "dead_intervention"
    # the measured stage itself failed -> rerun
    d = classify_run_outcome(trials_valid=False, failing_stage="live_trials")
    assert d["decision"] == "rerun" and d["run_class"] == "experiment_failure"

def test_ledger_schema_rejects_incident_rows():
    assert ledger.row_errors({"id": "E1", "kind": "REF", "pointer": "x", "locator": "", "expect": "", "claim": "", "used_by": ""})
    assert any("integer line number" in e for e in ledger.row_errors(
        {"id": "E2", "kind": "CODE", "pointer": "abc:z.ts", "locator": "loop-exit", "expect": "", "claim": "", "used_by": ""}))
    assert ledger.row_errors({"id": "E3", "kind": "RUN", "pointer": "r", "locator": "988", "expect": "x", "claim": "c", "used_by": "H"}) == []

def test_obsidian_adapter_english_folders(tmp_path):
    # the Korean folder names were coupling; prove they are now parameters
    base = tmp_path; (base / "hyp").mkdir(); (base / "exp").mkdir()
    (base / "hyp" / "H1.md").write_text(
        "---\nrecord_kind: hypothesis\nhypothesis_id: H1\nverdict: supported\n---\nbody\n", encoding="utf-8")
    (base / "exp" / "e1.md").write_text(
        "---\nrecord_kind: experiment\nrun_id: r1\n---\n## Relations\n- tests [[x/hyp/H1 thing]] (y)\n", encoding="utf-8")
    from rnd_kit.adapters.obsidian import ObsidianState
    st = ObsidianState(str(base), hyp_subdir="hyp", mirror_subdir="exp", hyp_folder_token="hyp")
    hyps = {h["id"]: h for h in st.hypotheses()}
    assert hyps["H1"]["verdict"] == "supported" and hyps["H1"]["ran"] is True
    assert st.experiments()[0]["tests"] is True


def test_reference_adapter_swaps_and_validates():
    from rnd_kit.adapters import reference as ref
    assert ref.build({}).scheme == "none"                       # default off
    pat = r"^\d{4}\.\d{4,6}$"
    cmd = ref.build({"reference": {"adapter": "command", "register_cmd": "echo {ids}", "id_pattern": pat}})
    r = cmd.register(["2611.35039", "not-an-id"])               # validate before running
    assert r["submitted"] == ["2611.35039"]
    assert r["rejected"] == ["not-an-id"] and r["ok"]
