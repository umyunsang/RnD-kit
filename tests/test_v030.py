"""v0.3.0 regressions: the registrar runs without a shell and files by project; gray_band (the wiki's spelling)
needs a reflection like gray-band; a pruned hypothesis leaves the frontier; the generated phase docs are in sync
and name only tools that exist."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from rnd_kit.adapters import reference as ref  # noqa: E402
from rnd_kit.core.gates import reflection_required  # noqa: E402
from rnd_kit.core.status import build_state  # noqa: E402

PAT = r"^\d{4}\.\d{4,6}$"


def test_argv_registrar_expands_ids_and_project_without_shell():
    r = ref.build({"reference": {"adapter": "command", "id_pattern": PAT,
                                 "register_argv": [sys.executable, "-c",
                                                   "import sys,json;print(json.dumps(sys.argv[1:]))",
                                                   "{ids}", "--project", "{project}", "{ids_json}"]}})
    res = r.register(["2611.35039", "2401.00001", "x; rm -rf ~"], project="SmartXK")
    assert res["ok"] and res["rejected"] == ["x; rm -rf ~"]
    argv = json.loads(res["stdout_tail"].splitlines()[-1])
    assert argv == ["2611.35039", "2401.00001", "--project", "SmartXK", json.dumps(["2611.35039", "2401.00001"])]


def test_registrar_refuses_missing_or_unsafe_project():
    r = ref.build({"reference": {"adapter": "command", "id_pattern": PAT,
                                 "register_argv": ["echo", "{ids}", "{project}"]}})
    assert not r.register(["2611.35039"])["ok"]                       # no project given
    assert not r.register(["2611.35039"], project="a b; rm")["ok"]   # not a folder name
    assert r.register(["2611.35039"], project="H1-27")["ok"]


def test_legacy_shell_template_quotes_project():
    r = ref.build({"reference": {"adapter": "command", "id_pattern": PAT, "project": "SmartX",
                                 "register_cmd": "echo {ids} {project}"}})
    res = r.register(["2611.35039"])
    assert res["ok"] and res["stdout_tail"].strip() == "2611.35039 SmartX"


def test_gray_band_spellings_need_reflection():
    for v in ("gray_band", "gray-band", "refuted", "inconclusive"):
        assert not reflection_required(v, "no decision recorded")
    assert reflection_required("gray_band", "결정(/r.iterate): refine → [[D-1]]")
    assert reflection_required("supported", "")


def test_pruned_hypothesis_leaves_frontier():
    st = build_state([{"id": "P", "verdict": "pruned", "prereqs": [], "ran": False, "deferred": False},
                      {"id": "Q", "verdict": "pending", "prereqs": [], "ran": False, "deferred": False}], [])
    assert st["hypotheses"]["P"]["status"] == "COMPLETED"
    assert st["frontier"] == ["Q"]


def test_phase_docs_in_sync_and_tools_exist():
    p = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_phase_docs.py"), "--check"], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
    dead = ("orx-research-wiki", "orx-logs", "r_gate.py", "r_citation_f1.py", "mcp.scifig.ai", "/research.",
            "the delegate tool", "record_kind=reflection", "Semantic Scholar")
    for f in list((ROOT / "skills").glob("r-*/SKILL.md")) + list((ROOT / "commands").glob("r.*.md")) + \
            list((ROOT / "memory").glob("*.md")) + list((ROOT / "templates").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        for d in dead:
            assert d not in text, f"{f.relative_to(ROOT)} still names {d!r}"
