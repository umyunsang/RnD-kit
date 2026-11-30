"""Reference-manager adapter: register cited evidence (Zotero, BibTeX, …).

The research pipeline should not just cite a paper — it should register it, so the
evidence is a durable node, not a dangling inline link (the Zotero worker in
PaperOrchestra, E172, and the project's idempotent lit_capture pipeline do this).
This is the swappable boundary: a field using Zotero points `register_cmd` at its
idempotent capture tool; a LaTeX project points it at a BibTeX writer; `none`
disables it. The core never knows which — it just asks the adapter to register ids.
"""
from __future__ import annotations
import re, shlex, subprocess

class NoneReference:
    scheme = "none"
    def register(self, ids, id_pattern=None):
        return {"adapter": "none", "requested": list(ids), "registered": [], "note": "reference registration disabled"}

class CommandReference:
    """Runs a configured, idempotent registrar command. {ids} -> validated, space-joined ids."""
    def __init__(self, cmd_template, id_pattern=r'^[\w./:-]+$'):
        self.cmd_template = cmd_template
        self.id_re = re.compile(id_pattern)
    def register(self, ids, id_pattern=None):
        pat = re.compile(id_pattern) if id_pattern else self.id_re
        good = [i for i in ids if pat.match(i)]
        bad = [i for i in ids if not pat.match(i)]
        if not good:
            return {"adapter": "command", "requested": list(ids), "registered": [], "rejected": bad,
                    "note": "no id matched the scheme pattern"}
        cmd = self.cmd_template.replace("{ids}", " ".join(shlex.quote(i) for i in good))
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
        return {"adapter": "command", "requested": list(ids), "submitted": good, "rejected": bad,
                "returncode": p.returncode, "stdout_tail": "\n".join(p.stdout.splitlines()[-12:]),
                "ok": p.returncode == 0}

def build(cfg):
    r = cfg.get("reference", {})
    if r.get("adapter", "none") == "command" and r.get("register_cmd"):
        return CommandReference(r["register_cmd"], r.get("id_pattern", r'^[\w./:-]+$'))
    return NoneReference()
