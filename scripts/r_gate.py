#!/usr/bin/env python3
"""r_gate — artifact/graph gate for an OpenResearch experiment node.

Faithful port of YouRA (PrayPrey/Your-Research-Agent)
`.claude/hooks/phase_output_verifier.py` to the Obsidian wiki + orx run bundle.
Mirrors `_check` (exists / non-empty / no-unfilled / contains), the per-phase
check registry, `_check_phase4_reflection_outcome_when_gate_failed` (a FAILED/
inconclusive verdict MUST carry a reflection outcome), `_check_no_synthetic_dataset`,
and the verify-and-write-json summary. stdlib only.

GATE D+E (analyze+run) over a hypothesis note + its experiment mirror + run bundle:
the frozen rule is registered, the mirror `tests` the hypothesis (graph gap = 0),
real data exists, and any non-supported verdict is backed by a reflection.
"""
import json, re, os, sys, argparse, glob
from datetime import datetime

# template leftovers that mean a field was never filled (our "{{UNFILLED:" analog)
UNFILLED = ["<H-id>", "<claim>", "<YYYY-MM-DD>", "<slug>", "<Project>", "<chat id>",
            "<the ", "<one-line", "<code@commit", "<primary metric", "<numbered,"]

def parse_frontmatter(text):
    if not text.startswith('---'):
        return {}, text
    end = text.find('\n---', 3)
    if end == -1:
        return {}, text
    fm, body = text[3:end], text[end+4:]
    data, cur = {}, None
    for line in fm.splitlines():
        if not line.strip():
            continue
        if re.match(r'^\s*-\s+', line) and cur:
            data.setdefault(cur, [])
            if isinstance(data[cur], list):
                data[cur].append(line.strip()[2:].strip().strip('"\''))
            continue
        m = re.match(r'^([A-Za-z0-9_]+):\s*(.*)$', line)
        if m:
            k, v = m.group(1), m.group(2).strip()
            data[k] = v.strip('"\'') if v else []
            cur = k if v == '' else None
    return data, body

def _check(path, need_contains=None, check_unfilled=False):
    e = {"file": os.path.basename(path), "ok": False}
    if not os.path.exists(path):
        e["exists"] = False; return e
    e["exists"] = True
    text = open(path, encoding='utf-8', errors='ignore').read()
    e["size"] = len(text)
    if not text.strip():
        e["empty"] = True; return e
    if check_unfilled:
        left = [t for t in UNFILLED if t in text]
        e["no_unfilled"] = not left
        if left:
            e["unfilled"] = left; return e
    if need_contains:
        key = "contains_" + re.sub(r'\W+', '_', need_contains)[:24]
        e[key] = need_contains in text
        if not e[key]:
            return e
    e["ok"] = True
    return e

def gate(hyp_path, mirror_path, bundle_dir):
    checks, errors = [], []
    # --- hypothesis note (frozen rule registered, filled) ---
    h_fm, h_body = parse_frontmatter(open(hyp_path, encoding='utf-8').read()) \
        if os.path.exists(hyp_path) else ({}, "")
    c = _check(hyp_path, check_unfilled=True); c["role"] = "hypothesis note"; checks.append(c)
    checks.append({"file": os.path.basename(hyp_path), "field": "record_kind",
                   "expected": "hypothesis", "actual": h_fm.get("record_kind"),
                   "ok": h_fm.get("record_kind") == "hypothesis"})
    checks.append({"file": os.path.basename(hyp_path), "field": "hypothesis_id",
                   "ok": bool(h_fm.get("hypothesis_id"))})
    checks.append(_check(hyp_path, need_contains="판정 규칙"))   # frozen judgment rule present
    # --- experiment mirror (tests the hypothesis; frozen rule in brief) ---
    m_fm, m_body = parse_frontmatter(open(mirror_path, encoding='utf-8').read()) \
        if os.path.exists(mirror_path) else ({}, "")
    cm = _check(mirror_path); cm["role"] = "experiment mirror"; checks.append(cm)
    checks.append({"file": os.path.basename(mirror_path), "field": "record_kind",
                   "expected": "experiment", "actual": m_fm.get("record_kind"),
                   "ok": m_fm.get("record_kind") == "experiment"})
    checks.append(_check(mirror_path, need_contains="decided"))   # frozen rule in ORX brief
    # the graph-coherence check: mirror `tests [[<this hypothesis>]]` (no hypothesis-less experiment)
    hyp_stem = os.path.splitext(os.path.basename(hyp_path))[0]
    tests_edge = bool(re.search(r'tests\s*\[\[[^\]]*' + re.escape(hyp_stem.split()[0]) + r'[^\]]*\]\]', m_body))
    checks.append({"file": os.path.basename(mirror_path), "field": "tests_edge",
                   "detail": f"tests [[{hyp_stem[:24]}...]]", "ok": tests_edge})
    if not tests_edge:
        errors.append("GRAPH GAP: experiment mirror does not `tests` its hypothesis")
    # --- no synthetic data (real target) ---
    syn = bool(re.search(r'[Tt]ype\s*:\s*`?synthetic|FAILED_NO_REAL_DATA|dataset_type\s*:\s*["\'`]?synthetic', m_body))
    checks.append({"file": os.path.basename(mirror_path), "field": "no_synthetic_data", "ok": not syn})
    # --- run bundle has real measured data ---
    metrics = glob.glob(os.path.join(bundle_dir, "trial_*_metrics.json")) if bundle_dir else []
    checks.append({"file": "run bundle", "field": "trial_metrics",
                   "detail": f"{len(metrics)} trial metrics json", "ok": len(metrics) > 0})
    # --- reflection-on-fail (YouRA _check_phase4_reflection_outcome_when_gate_failed) ---
    verdict = (h_fm.get("verdict") or "").lower()
    if verdict in ("refuted", "inconclusive", "gray-band"):
        has_reflection = ("/r.iterate" in h_body) or ("결정(/r.iterate)" in h_body) or ("결정" in h_body and ("refine" in h_body or "stop" in h_body or "branch" in h_body))
        checks.append({"file": os.path.basename(hyp_path), "field": "reflection_outcome",
                       "detail": f"verdict={verdict!r} requires a /r.iterate decision in 판단 이력",
                       "ok": has_reflection})
        if not has_reflection:
            errors.append(f"verdict={verdict} but no reflection/iterate decision persisted")
    passed = all(c["ok"] for c in checks) and not errors
    return {
        "gate": "analyze+run (D+E)",
        "hypothesis": os.path.basename(hyp_path),
        "verified_at": datetime.now().isoformat(timespec="seconds"),
        "passed": passed,
        "checks": checks,
        "errors": errors,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hyp", required=True)
    ap.add_argument("--mirror", required=True)
    ap.add_argument("--bundle", default="")
    a = ap.parse_args()
    res = gate(a.hyp, a.mirror, a.bundle)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["passed"] else 2)

if __name__ == "__main__":
    main()
