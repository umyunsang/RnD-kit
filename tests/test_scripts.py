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
