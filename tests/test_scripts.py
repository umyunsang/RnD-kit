"""Repo-level tests for the bundled gate scripts (K-Dense discipline)."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"

def _run(script, *argv):
    out = subprocess.run([sys.executable, str(SCRIPTS / script), *argv],
                         capture_output=True, text=True)
    return out

def test_citation_f1_pass_and_fail(tmp_path):
    led = tmp_path / "ledger.tsv"
    led.write_text("E1\tPAPER\t2611.35039\tp.1\tx\tbaseline\tP-X\n"
                   "E2\tPAPER\t2609.28572\tp.1\tx\tverifier\tP-X\n", encoding="utf-8")
    gold_pass = tmp_path / "gp.json"; gold_pass.write_text('{"P0":["2611.35039","2609.28572"],"P1":[]}')
    r = _run("r_citation_f1.py", "--hyp-id", "P-X", "--ledger", str(led), "--gold", str(gold_pass))
    assert r.returncode == 0
    assert json.loads(r.stdout)["p0_recall"] == 1.0
    gold_fail = tmp_path / "gf.json"; gold_fail.write_text('{"P0":["2611.35039","2609.28572","9999.99999"],"P1":[]}')
    r2 = _run("r_citation_f1.py", "--hyp-id", "P-X", "--ledger", str(led), "--gold", str(gold_fail))
    assert r2.returncode == 2
    assert "9999.99999" in json.loads(r2.stdout)["missing_p0"]

def test_citation_evaluate_math():
    sys.path.insert(0, str(SCRIPTS))
    import r_citation_f1 as m
    res = m.evaluate_from_data({"a", "b"}, {"a", "b"}, set())
    assert res["overall_f1"] == 1.0 and res["p0_recall"] == 1.0

def test_scripts_are_stdlib_only():
    # the three gate scripts must import nothing outside the stdlib
    for s in ["r_gate.py", "r_state.py", "r_citation_f1.py"]:
        src = (SCRIPTS / s).read_text()
        for bad in ["import yaml", "import requests", "import numpy"]:
            assert bad not in src, f"{s} must stay stdlib-only"

# ---- v0.1.2: checks learned from failures ----
def _import(name):
    sys.path.insert(0, str(SCRIPTS))
    return __import__(name)

VOCAB = """---
record_kinds:
  hypothesis: hypothesis
  experiment: experiment
  decision: decision
ignored_record_kinds:
- operating_rule
relations:
  tests:
    class: test
  addresses:
    class: address
vocabulary_version: 1
---
"""

def test_vocab_rejects_unregistered_kind_and_relation(tmp_path):
    g = _import("r_gate")
    reg = tmp_path / "vocab.md"; reg.write_text(VOCAB, encoding="utf-8")
    v = g.load_vocab(str(reg))
    assert v["kinds"] == {"hypothesis", "experiment", "decision"} and "tests" in v["relations"]
    bad = tmp_path / "bad.md"
    bad.write_text("---\nrecord_kind: governance\n---\n## Relations\n- establishes_baseline_for [[X]] (old)\n", encoding="utf-8")
    fm, body = g.parse_frontmatter(bad.read_text(encoding="utf-8"))
    res = {c["field"]: c for c in g.vocab_checks(v, str(bad), fm, body)}
    assert not res["record_kind_registered"]["ok"]
    assert res["relations_registered"]["unregistered"] == ["establishes_baseline_for"]
    good = tmp_path / "good.md"
    good.write_text("---\nrecord_kind: operating_rule\n---\n## Relations\n- addresses [[Q]] (q)\n", encoding="utf-8")
    fm, body = g.parse_frontmatter(good.read_text(encoding="utf-8"))
    assert all(c["ok"] for c in g.vocab_checks(v, str(good), fm, body))

def test_dead_intervention_detector(tmp_path):
    g = _import("r_gate")
    dead = tmp_path / "dead.log"; dead.write_text("loop exit\ntermination-verdict class=x\n", encoding="utf-8")
    alive = tmp_path / "alive.log"; alive.write_text("convergence HELD by verifier (filed=0)\n", encoding="utf-8")
    assert not g.fires_check([str(dead)], r"convergence HELD", 1)["ok"]
    assert g.fires_check([str(dead), str(alive)], r"convergence HELD", 1)["ok"]

def test_state_reports_graph_gaps(tmp_path):
    s = _import("r_state")
    (tmp_path / "linked.md").write_text("---\nrecord_kind: experiment\n---\n## Relations\n- tests [[H]] (x)\n", encoding="utf-8")
    (tmp_path / "orphan.md").write_text("---\nrecord_kind: experiment\n---\n## Relations\n", encoding="utf-8")
    assert s.graph_gaps(str(tmp_path)) == ["orphan.md"]

def test_ready_once_prerequisites_are_validated():
    s = _import("r_state")
    assert s.verdict_to_status("inconclusive", False, ["H3"], frozenset({"H3"})) == "READY"
    assert s.verdict_to_status("inconclusive", False, ["A1"], frozenset({"H3"})) == "NOT_STARTED"
    assert s.verdict_to_status("inconclusive", True, ["A1"], frozenset()) == "IN_PROGRESS"

def test_deferred_hypothesis_is_blocked(tmp_path):
    s = _import("r_state")
    h = tmp_path / "h"; m = tmp_path / "m"; h.mkdir(); m.mkdir()
    (h / "P-X parked.md").write_text("---\nrecord_kind: hypothesis\nhypothesis_id: P-X\nverdict: inconclusive\ntrack: deferred\nvalid_until: '2026-11-30'\n---\nbody\n", encoding="utf-8")
    e = s.scan(str(h), str(m))
    assert e["P-X"]["status"] == "BLOCKED"

def test_ledger_refuses_bad_rows(tmp_path):
    led = tmp_path / "e.tsv"
    led.write_text("id\tkind\tpointer\tlocator\texpect\tclaim\tused_by\nE1\tRUN\tabc\t5\tx\tc\tH\n", encoding="utf-8")
    import subprocess
    def ap(**kw):
        flat = []
        for k, v in kw.items():
            flat += ["--" + k.replace("_", "-"), v]
        return subprocess.run([sys.executable, str(SCRIPTS / "r_ledger.py"), "append", str(led), *flat], capture_output=True, text=True)
    # REF is not a known kind -> refused
    r = ap(id="E2", kind="REF", pointer="github.com/x", locator="README", expect="y", claim="c", used_by="H")
    assert r.returncode == 2 and "kind" in r.stderr
    # CODE with a non-numeric locator -> refused (the exact incident)
    r = ap(id="E3", kind="CODE", pointer="abc123:path.ts", locator="loop-exit", expect="y", claim="c", used_by="H")
    assert r.returncode == 2 and "integer line number" in r.stderr
    # a clean RUN row -> appended
    r = ap(id="E4", kind="RUN", pointer="runid", locator="988", expect="COMPLETE", claim="c", used_by="H")
    assert r.returncode == 0
    assert "E4" in led.read_text()
