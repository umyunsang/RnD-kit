"""Field-independent research-state machine.

The status machine and stuck-state promotion are YouRA's (arXiv:2610.01097,
E163); readiness-needs-validated-prerequisites and deferred->BLOCKED were added
after the first real /r.observe. Pure functions over adapter-provided records —
no wiki schema, no field terms. An adapter turns a project's notes/DB into the
Hyp/Exp dicts below; this module is identical for any field.
"""
from __future__ import annotations

KNOWN = {"READY", "IN_PROGRESS", "NOT_STARTED", "COMPLETED", "VALIDATED", "FAILED", "BLOCKED"}
ACTIVE = {"READY", "IN_PROGRESS"}
TERMINAL = {"COMPLETED", "VALIDATED", "FAILED", "BLOCKED"}

def verdict_to_status(verdict, ran, prereqs, validated=frozenset()):
    v = (verdict or "").lower()
    if v == "supported":
        return "VALIDATED"
    if v == "refuted":
        return "FAILED"
    if v == "pruned":
        return "COMPLETED"   # pruned at /r.predict: closed without a run
    if ran:
        return "IN_PROGRESS"
    return "READY" if all(p in validated for p in prereqs) else "NOT_STARTED"

def build_state(hypotheses, experiments):
    """hypotheses: [{id, verdict, prereqs, ran, deferred}]; experiments: [{id, tests}].
    Returns the normalized state, frontier, graph gaps, promotions and counts."""
    entries = {h["id"]: dict(h) for h in hypotheses}
    validated = frozenset(i for i, e in entries.items() if str(e.get("verdict", "")).lower() == "supported")
    for hid, e in entries.items():
        if e.get("deferred") and str(e.get("verdict", "")).lower() not in ("supported", "refuted"):
            e["status"] = "BLOCKED"
        else:
            st = verdict_to_status(e.get("verdict"), e.get("ran"), e.get("prereqs", []), validated)
            e["status"] = st if st in KNOWN else "NOT_STARTED"
    promoted = _promote(entries)
    gaps = [x["id"] for x in experiments if not x.get("tests")]
    frontier = sorted(i for i, e in entries.items() if e["status"] in ACTIVE)
    counts = {s: sum(1 for e in entries.values() if e["status"] == s)
              for s in sorted(KNOWN) if any(e["status"] == s for e in entries.values())}
    return {"hypotheses": entries, "frontier": frontier, "promoted": promoted, "gaps": gaps, "counts": counts}

def _promote(entries):
    statuses = {e["status"] for e in entries.values()}
    promoted = []
    if entries and not (statuses & ACTIVE) and not (statuses & TERMINAL):
        for hid, e in entries.items():
            if e["status"] == "NOT_STARTED" and not e.get("prereqs"):
                e["status"] = "READY"; promoted.append(hid)
    return promoted
