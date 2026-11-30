"""Field-independent evidence-ledger schema guard (ProbeAgent arXiv:2611.26897:
validate at the boundary so the governance checker never sees an unparseable row).
Columns: id, kind, pointer, locator, expect, claim, used_by."""
from __future__ import annotations
import re
KINDS = {"RUN", "FILE", "CODE", "JSON", "MANUAL", "WIKI", "PAPER"}
INT_LOCATOR = {"RUN", "CODE"}
ARXIV = re.compile(r"^\d{4}\.\d{4,6}$")
COLS = ("id", "kind", "pointer", "locator", "expect", "claim", "used_by")

def row_errors(r, seen_ids=None):
    e = []; rid, kind, ptr, loc = r.get("id", ""), r.get("kind", ""), r.get("pointer", ""), r.get("locator", "")
    if not re.match(r"^E\d+$", rid or ""): e.append(f"id {rid!r} must look like E123")
    if seen_ids is not None and rid in seen_ids: e.append(f"duplicate id {rid}")
    if kind not in KINDS: e.append(f"kind {kind!r} not in {sorted(KINDS)}")
    if len(r) != 7 or any(v is None for v in r.values()): e.append("row must have exactly 7 columns")
    if kind in INT_LOCATOR and loc and not re.match(r"^\d+$", str(loc)):
        e.append(f"{kind} locator must be an integer line number, got {loc!r}")
    if kind == "PAPER" and not ARXIV.match(ptr): e.append(f"PAPER pointer {ptr!r} must be arXiv NNNN.NNNNN")
    if kind == "CODE" and ":" not in ptr: e.append(f"CODE pointer {ptr!r} must be <commit>:<path>")
    return e
