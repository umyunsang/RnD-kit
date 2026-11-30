#!/usr/bin/env python3
"""r_ledger — a schema-validating append for the evidence ledger.

The fix for the keep/fail incident: a malformed ledger row (a REF kind the
checker didn't know, a non-numeric line-number locator) was appended by hand,
then crashed the governed export stage and failed a valid experiment. SOTA says
the control plane validates at the boundary (ProbeAgent arXiv:2611.26897: a
checker that accepts a malformed input "can give misleading results"). So the
row is validated at WRITE: a bad row is refused before it ever reaches the ledger,
and `validate` re-checks an existing ledger's schema. stdlib only.

Resolution (does the pointer resolve?) stays with the project's own checker;
this guards the SCHEMA so that checker never sees a row it cannot parse.

Columns: id<TAB>kind<TAB>pointer<TAB>locator<TAB>expect<TAB>claim<TAB>used_by
"""
import argparse, csv, re, sys

KINDS = {"RUN", "FILE", "CODE", "JSON", "MANUAL", "WIKI", "PAPER"}
INT_LOCATOR = {"RUN", "CODE"}            # locator must be a line number
ARXIV = re.compile(r"^\d{4}\.\d{4,6}$")

def row_errors(r: dict, seen_ids=None) -> list:
    e = []
    rid, kind, ptr, loc = r.get("id", ""), r.get("kind", ""), r.get("pointer", ""), r.get("locator", "")
    if not rid or not re.match(r"^E\d+$", rid):
        e.append(f"id {rid!r} must look like E123")
    if seen_ids is not None and rid in seen_ids:
        e.append(f"duplicate id {rid}")
    if kind not in KINDS:
        e.append(f"kind {kind!r} not in {sorted(KINDS)}")
    if any(v is None for v in r.values()) or len(r) != 7:
        e.append("row must have exactly 7 columns")
    if kind in INT_LOCATOR and loc and not re.match(r"^\d+$", str(loc)):
        e.append(f"{kind} locator must be an integer line number, got {loc!r}")
    if kind == "PAPER" and not ARXIV.match(ptr):
        e.append(f"PAPER pointer {ptr!r} must be an arXiv id NNNN.NNNNN")
    if kind == "CODE" and ":" not in ptr:
        e.append(f"CODE pointer {ptr!r} must be <commit>:<path>")
    return e

def validate(path: str) -> int:
    rows = list(csv.DictReader(open(path), delimiter="\t"))
    seen, bad = set(), 0
    for i, r in enumerate(rows, 2):
        errs = row_errors(r, seen); seen.add(r.get("id"))
        if errs:
            bad += 1
            print(f"line {i} {r.get('id')}: " + "; ".join(errs))
    print(f"{len(rows)} rows, {bad} schema-broken")
    return 1 if bad else 0

def append(path: str, row: dict) -> int:
    seen = {r["id"] for r in csv.DictReader(open(path), delimiter="\t")}
    errs = row_errors(row, seen)
    if errs:
        print("REFUSED (schema):\n  " + "\n  ".join(errs), file=sys.stderr)
        return 2
    for k in ("pointer", "locator", "expect", "claim", "used_by"):
        if "\t" in str(row[k]) or "\n" in str(row[k]):
            print(f"REFUSED: {k} contains a tab or newline", file=sys.stderr)
            return 2
    line = "\t".join(str(row[c]) for c in ("id", "kind", "pointer", "locator", "expect", "claim", "used_by"))
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"appended {row['id']} ({row['kind']})")
    return 0

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate"); v.add_argument("ledger")
    a = sub.add_parser("append"); a.add_argument("ledger")
    for col in ("id", "kind", "pointer", "locator", "expect", "claim", "used-by"):
        a.add_argument("--" + col, required=True)
    args = ap.parse_args()
    if args.cmd == "validate":
        sys.exit(validate(args.ledger))
    row = {"id": args.id, "kind": args.kind, "pointer": args.pointer, "locator": args.locator,
           "expect": args.expect, "claim": args.claim, "used_by": getattr(args, "used_by")}
    sys.exit(append(args.ledger, row))

if __name__ == "__main__":
    main()
