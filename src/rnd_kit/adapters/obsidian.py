"""Obsidian/markdown state adapter. The coupling that used to be hard-coded
(Korean folder names, the frontmatter keys, the tests-edge regex) is now
constructor parameters, so another lab points it at English folders and its own
record kinds without touching the core."""
from __future__ import annotations
import os, re, glob

def parse_frontmatter(text):
    if not text.startswith('---'):
        return {}, text
    end = text.find('\n---', 3)
    if end == -1:
        return {}, text
    fm, body = text[3:end], text[end + 4:]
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

class ObsidianState:
    def __init__(self, base, hyp_subdir="가설", mirror_subdir="실험/ORX",
                 hyp_folder_token="가설", hyp_kind="hypothesis", exp_kind="experiment"):
        self.hyp_dir = os.path.join(base, hyp_subdir)
        self.mirror_dir = os.path.join(base, mirror_subdir)
        self.tok = re.escape(hyp_folder_token)
        self.hyp_kind, self.exp_kind = hyp_kind, exp_kind

    def _ran_ids(self):
        ran = set()
        for mp in glob.glob(os.path.join(self.mirror_dir, "*.md")):
            fm, body = parse_frontmatter(open(mp, encoding='utf-8', errors='ignore').read())
            if not fm.get("run_id"):
                continue
            for hid in re.findall(r'tests\s*\[\[[^\]]*?/' + self.tok + r'/([^\]\.]+)', body):
                m = re.match(r'\s*(P-H\d+\w*|P-H\d+|[A-Z]+-?\d+|H\d+|D\d+|A\d+|L-\d+)', hid)
                if m:
                    ran.add(m.group(1))
        return ran

    def hypotheses(self):
        ran = self._ran_ids(); out = []
        for hp in glob.glob(os.path.join(self.hyp_dir, "*.md")):
            fm, body = parse_frontmatter(open(hp, encoding='utf-8', errors='ignore').read())
            if fm.get("record_kind") != self.hyp_kind:
                continue
            hid = fm.get("hypothesis_id") or os.path.splitext(os.path.basename(hp))[0].split()[0]
            prereqs = re.findall(r'builds_on\s*\[\[[^\]]*?/' + self.tok + r'/\s*([A-Z0-9\-]+)', body)
            deferred = (str(fm.get("track") or "") == "deferred"
                        or str(fm.get("status") or "") in ("deferred", "archived", "superseded"))
            out.append({"id": hid, "verdict": fm.get("verdict") or "unset", "prereqs": prereqs,
                        "ran": hid in ran, "deferred": deferred, "title": os.path.basename(hp)})
        return out

    def experiments(self):
        out = []
        for mp in glob.glob(os.path.join(self.mirror_dir, "*.md")):
            fm, body = parse_frontmatter(open(mp, encoding='utf-8', errors='ignore').read())
            if fm.get("record_kind") != self.exp_kind:
                continue
            tests = bool(re.search(r'^\s*-\s+tests\s+\[\[', body, re.M))
            out.append({"id": os.path.basename(mp), "tests": tests, "title": os.path.basename(mp)})
        return out
