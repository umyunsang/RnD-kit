#!/usr/bin/env python3
"""r_state — derive & self-heal the research state from the Obsidian wiki graph.

Faithful port of YouRA `.claude/hooks/fix_verification_state.py` to the LLM wiki.
Instead of one drifting verification_state.yaml, the persistent state IS the graph:
hypothesis notes (verdict) + experiment mirrors (tests edges, run_id). This scans
them, normalizes each hypothesis into the YouRA status machine
{READY, IN_PROGRESS, NOT_STARTED, COMPLETED, VALIDATED, FAILED, BLOCKED}, applies
the stuck-state promotion (nothing ACTIVE and nothing TERMINAL -> promote a
prerequisite-free NOT_STARTED to READY), writes a .bak of the prior derived state,
and emits the frontier for /r.observe. stdlib only.
"""
import json, re, os, sys, argparse, glob

KNOWN = {"READY","IN_PROGRESS","NOT_STARTED","COMPLETED","VALIDATED","FAILED","BLOCKED"}
ACTIVE = {"READY","IN_PROGRESS"}
TERMINAL = {"COMPLETED","VALIDATED","FAILED","BLOCKED"}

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

def verdict_to_status(verdict, ran, prereqs, validated=frozenset()):
    """YouRA semantics: a hypothesis is READY once every prerequisite is VALIDATED,
    not merely when it has none (fixed after the first real /r.observe)."""
    v = (verdict or "").lower()
    if v == "supported":
        return "VALIDATED"
    if v == "refuted":
        return "FAILED"
    # inconclusive / gray-band / unset
    if ran:
        return "IN_PROGRESS"
    return "READY" if all(p in validated for p in prereqs) else "NOT_STARTED"

def scan(hyp_dir, mirror_dir):
    # map hypothesis-id -> set of mirrors that test it and whether any ran
    ran_ids = set()
    for mp in glob.glob(os.path.join(mirror_dir, "*.md")):
        mfm, mbody = parse_frontmatter(open(mp, encoding='utf-8', errors='ignore').read())
        has_run = bool(mfm.get("run_id"))
        for hid in re.findall(r'tests\s*\[\[[^\]]*?/가설/([^\]\.]+)', mbody):
            # match the H-id token at the start of the linked note title
            m = re.match(r'\s*(P-H\d+|[A-Z]\d+|H\d+|D\d+|A\d+)', hid)
            if m and has_run:
                ran_ids.add(m.group(1))
    entries = {}
    for hp in glob.glob(os.path.join(hyp_dir, "*.md")):
        fm, body = parse_frontmatter(open(hp, encoding='utf-8', errors='ignore').read())
        if fm.get("record_kind") != "hypothesis":
            continue
        hid = fm.get("hypothesis_id") or os.path.splitext(os.path.basename(hp))[0].split()[0]
        prereqs = re.findall(r'builds_on\s*\[\[[^\]]*?/가설/\s*([A-Z0-9\-]+)', body)
        deferred = (str(fm.get("track") or "") == "deferred"
                    or str(fm.get("status") or "") in ("deferred", "archived", "superseded"))
        entries[hid] = {"verdict": fm.get("verdict") or "unset", "prerequisites": prereqs,
                        "ran": hid in ran_ids, "deferred": deferred, "title": os.path.basename(hp)}
    # second pass: readiness depends on the prerequisites' own verdicts
    validated = frozenset(h for h, e in entries.items() if str(e["verdict"]).lower() == "supported")
    for hid, e in entries.items():
        # a deferred / archived / superseded hypothesis is parked: BLOCKED, never on the frontier
        st = "BLOCKED" if e["deferred"] and str(e["verdict"]).lower() not in ("supported", "refuted") \
            else verdict_to_status(e["verdict"], e["ran"], e["prerequisites"], validated)
        e["status"] = st if st in KNOWN else "NOT_STARTED"
    return entries

def graph_gaps(mirror_dir):
    """Experiments that `tests` no hypothesis (the pipeline-graph gap). Learned: three
    S2 mirrors silently lost their links and no session noticed."""
    gaps = []
    for mp in sorted(glob.glob(os.path.join(mirror_dir, "*.md"))):
        mfm, mbody = parse_frontmatter(open(mp, encoding='utf-8', errors='ignore').read())
        if mfm.get("record_kind") != "experiment":
            continue
        if not re.search(r'^\s*-\s+tests\s+\[\[', mbody, re.M):
            gaps.append(os.path.basename(mp))
    return gaps

def normalize_and_promote(entries):
    statuses = {e["status"] for e in entries.values()}
    promoted = []
    if entries and not (statuses & ACTIVE) and not (statuses & TERMINAL):
        for hid, e in entries.items():
            if e["status"] == "NOT_STARTED" and not e["prerequisites"]:
                e["status"] = "READY"; promoted.append(hid)
    return promoted

def main():
    ap = argparse.ArgumentParser(
        description="Derive the research frontier from an Obsidian wiki. "
                    "Set RND_WIKI_BASE (the project folder holding 가설/ and 실험/ORX/) "
                    "or pass --hyp-dir/--mirror-dir.")
    base = os.environ.get("RND_WIKI_BASE")
    ap.add_argument("--hyp-dir", default=None, help="dir of hypothesis notes (default: $RND_WIKI_BASE/가설)")
    ap.add_argument("--mirror-dir", default=None, help="dir of experiment mirrors (default: $RND_WIKI_BASE/실험/ORX)")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    a.hyp_dir = a.hyp_dir or (base + "/가설" if base else None)
    a.mirror_dir = a.mirror_dir or (base + "/실험/ORX" if base else None)
    if not a.hyp_dir or not a.mirror_dir:
        sys.exit("set RND_WIKI_BASE or pass --hyp-dir and --mirror-dir")
    entries = scan(a.hyp_dir, a.mirror_dir)
    promoted = normalize_and_promote(entries)
    frontier = sorted(h for h, e in entries.items() if e["status"] in ACTIVE)
    state = {"hypotheses": entries, "frontier": frontier, "promoted": promoted,
             "gaps": graph_gaps(a.mirror_dir),
             "counts": {s: sum(1 for e in entries.values() if e["status"] == s)
                        for s in sorted(KNOWN) if any(e["status"] == s for e in entries.values())}}
    if a.out:
        if os.path.exists(a.out):
            os.replace(a.out, a.out + ".bak")      # YouRA .bak discipline
        json.dump(state, open(a.out, "w", encoding='utf-8'), ensure_ascii=False, indent=2)
    print(json.dumps(state, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
