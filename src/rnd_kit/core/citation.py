"""Field-independent citation-integrity metric (Reference-F1).

Faithful port of PaperOrchestra's evaluate_from_data (arXiv:2604.05018, E172):
overall precision/recall/f1 + P0/P1 recall; the gate is p0_recall == 1.0 (every
must-have citation present). Which id scheme (arXiv / DOI / PMID) is a citation
is decided by a CitationAdapter, not here, so the metric is the same in any field.
"""
from __future__ import annotations

def evaluate_from_data(gen_ids, gold_p0, gold_p1, norm):
    gen = {norm(x) for x in gen_ids}
    gt_p0 = {norm(x) for x in gold_p0}
    gt_p1 = {norm(x) for x in gold_p1} - gt_p0
    gt_all = gt_p0 | gt_p1
    gen_count, gt_count = len(gen), len(gt_all)
    tp = len(gen & gt_all); tp_p0 = len(gen & gt_p0); tp_p1 = len(gen & gt_p1)
    p = tp / gen_count if gen_count else 0.0
    r = tp / gt_count if gt_count else 0.0
    f1 = 2 * p * r / (p + r) if (p + r) else 0.0
    return {
        "overall_precision": round(p, 4), "overall_recall": round(r, 4), "overall_f1": round(f1, 4),
        "p0_recall": round(tp_p0 / len(gt_p0), 4) if gt_p0 else 0.0,
        "p1_recall": round(tp_p1 / len(gt_p1), 4) if gt_p1 else 0.0,
        "generated_ids": sorted(gen), "missing_p0": sorted(gt_p0 - gen),
        "passed_integrity": (len(gt_p0) > 0 and (gt_p0 <= gen)),
    }
