#!/usr/bin/env python3
"""r_citation_f1 — Reference-F1 citation-integrity gate for OpenResearch.

Faithful port of google-research/paper-orchestra `autoraters/citation_f1.py`
(ReferenceF1V1Evaluator.evaluate_from_data) to the OpenResearch evidence ledger
+ Obsidian hypothesis notes. Same output: overall precision/recall/f1 + P0/P1
recall. P0 = must-have (baselines compared, datasets used, core method built on,
competing explanation); P1 = good-to-have (background). Missing a P0 is the
integrity failure (p0_recall < 1.0).  stdlib only.

GEN  = arXiv ids a hypothesis actually cites: PAPER rows in evidence-ledger.tsv
       whose `used_by` == <H-id>, plus arXiv ids found in the note body/sources.
GOLD = {"P0": [...ids], "P1": [...ids]} a reviewer's required reference set.
"""
import json, re, sys, argparse

ARXIV = re.compile(r'\b(\d{4}\.\d{4,5})\b')

def norm_id(x: str) -> str:
    x = str(x).strip().lower()
    x = re.sub(r'^arxiv:', '', x)
    x = re.sub(r'v\d+$', '', x)          # drop version suffix
    return x

def gen_ids_from_ledger(ledger_path: str, hid: str) -> set:
    out = set()
    try:
        with open(ledger_path, encoding='utf-8') as f:
            for line in f:
                c = line.rstrip('\n').split('\t')
                if len(c) < 7:
                    continue
                kind, pointer, used_by = c[1], c[2], c[6]
                if kind == 'PAPER' and hid in used_by.split(','):
                    for m in ARXIV.findall(pointer + ' ' + c[5]):
                        out.add(norm_id(m))
    except FileNotFoundError:
        pass
    return out

def gen_ids_from_note(note_path: str) -> set:
    try:
        text = open(note_path, encoding='utf-8').read()
    except FileNotFoundError:
        return set()
    return {norm_id(m) for m in ARXIV.findall(text)}

def evaluate_from_data(gen_ids: set, gold_p0: set, gold_p1: set) -> dict:
    """Mirror of paper-orchestra evaluate_from_data()."""
    gen = {norm_id(x) for x in gen_ids}
    gt_p0 = {norm_id(x) for x in gold_p0}
    gt_p1 = {norm_id(x) for x in gold_p1} - gt_p0      # P0 takes precedence
    gt_all = gt_p0 | gt_p1
    gen_count, gt_count = len(gen), len(gt_all)
    gt_p0_count, gt_p1_count = len(gt_p0), len(gt_p1)

    tp_overall = len(gen & gt_all)
    tp_p0 = len(gen & gt_p0)
    tp_p1 = len(gen & gt_p1)

    overall_precision = tp_overall / gen_count if gen_count else 0.0
    overall_recall = tp_overall / gt_count if gt_count else 0.0
    overall_f1 = (2 * overall_precision * overall_recall /
                  (overall_precision + overall_recall)
                  if (overall_precision + overall_recall) else 0.0)
    p0_recall = tp_p0 / gt_p0_count if gt_p0_count else 0.0
    p1_recall = tp_p1 / gt_p1_count if gt_p1_count else 0.0
    missing_p0 = sorted(gt_p0 - gen)
    return {
        "overall_precision": round(overall_precision, 4),
        "overall_recall": round(overall_recall, 4),
        "overall_f1": round(overall_f1, 4),
        "p0_recall": round(p0_recall, 4),
        "p1_recall": round(p1_recall, 4),
        "generated_ids": sorted(gen),
        "missing_p0": missing_p0,
        "passed_integrity": (p0_recall == 1.0),   # the gate: all must-haves present
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hyp-id", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--note", default=None)
    ap.add_argument("--gold", required=True, help="JSON {P0:[],P1:[]}")
    a = ap.parse_args()
    gold = json.load(open(a.gold, encoding='utf-8'))
    gen = gen_ids_from_ledger(a.ledger, a.hyp_id)
    if a.note:
        gen |= gen_ids_from_note(a.note)
    res = evaluate_from_data(gen, set(gold.get("P0", [])), set(gold.get("P1", [])))
    res["hyp_id"] = a.hyp_id
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["passed_integrity"] else 2)

if __name__ == "__main__":
    main()
