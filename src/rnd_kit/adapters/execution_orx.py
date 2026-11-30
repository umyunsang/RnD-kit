"""OpenResearch (orx) execution adapter: the experiment tree + run engine. Swap
this for another lab's runner (a Slurm queue, a notebook grid, a CI matrix) — the
tree-record gate (a answered node must carry its result) is identical."""
from __future__ import annotations
import re, subprocess

class OrxExecution:
    def _run(self, *a):
        try:
            return subprocess.run(["orx", *a], capture_output=True, text=True, timeout=60).stdout
        except Exception as e:
            return f"__error__ {e}"
    def node_notes(self, node_id):
        return self._run("exp", "desc", node_id)
    def node_answered(self, node_id):
        status = self._run("exp", "status", node_id)
        if status.startswith("__error__"):
            return None
        return bool(re.search(r'last run:\s*[0-9a-f-]{36}', status)) and \
               re.search(r'\b(done|failed|cancelled)\b', status) is not None
