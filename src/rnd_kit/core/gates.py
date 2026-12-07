"""Field-independent gate checks (YouRA phase_output_verifier arXiv:2610.01097,
E163): a filled artifact, a graph that links experiment->hypothesis, a reflection
behind every non-supported verdict, a registered vocabulary, a fired intervention.
Operate on text/records an adapter supplies, so the gate is the same in any field."""
from __future__ import annotations
import re

def check_unfilled(text, markers):
    left = [m for m in markers if m in text]
    return (not left, left)

def fires_check(logs_text, pattern, min_fires):
    per = {name: len(re.findall(pattern, txt)) for name, txt in logs_text.items()}
    total = sum(per.values())
    return {"total": total, "per_log": per, "ok": total >= min_fires}

def vocab_errors(kind, relation_names, registered_kinds, registered_relations):
    bad_rel = sorted(r for r in relation_names if r not in registered_relations)
    return {"kind_ok": kind in registered_kinds, "unregistered_relations": bad_rel}

def reflection_required(verdict, body, markers=("/r.iterate", "결정", "decision")):
    if (verdict or "").lower().replace("_", "-") not in ("refuted", "inconclusive", "gray-band"):
        return True
    return any(m in body for m in markers) and any(w in body for w in ("refine", "stop", "branch", "reset", "redesign", "/r.iterate"))
