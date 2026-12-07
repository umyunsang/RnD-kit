"""Reference-manager adapter: register cited evidence (Zotero, BibTeX, …).

The research pipeline should not just cite a paper — it should register it, so the
evidence is a durable node, not a dangling inline link (the Zotero worker in
PaperOrchestra, E172, and the project's idempotent lit_capture pipeline do this).
This is the swappable boundary: a field using Zotero points the registrar at its
idempotent capture tool; a LaTeX project points it at a BibTeX writer; `none`
disables it. The core never knows which — it just asks the adapter to register ids.

Two ways to configure the registrar (rnd.toml `[reference]`):
  register_argv = ["python3", "/path/lit_capture.py", "--ids", "{ids}", "--project", "{project}", "--apply"]
      preferred: run without a shell. "{ids}" as a whole element expands to one element per id;
      "{ids_json}" becomes a JSON array; "{project}" the project folder (from --project or [reference].project).
  register_cmd = "cd <dir> && python3 lit_capture.py --ids {ids} --project {project} --apply"
      legacy shell string; every substituted value is shell-quoted.
Ids are validated against the scheme pattern before anything runs; the project name against PROJECT_RE.
"""
from __future__ import annotations
import json, re, shlex, subprocess

PROJECT_RE = re.compile(r"^[A-Za-z0-9][\w.\-]{0,63}$")


class NoneReference:
    scheme = "none"

    def register(self, ids, id_pattern=None, project=None):
        return {"adapter": "none", "requested": list(ids), "registered": [], "note": "reference registration disabled"}


class CommandReference:
    """Runs a configured, idempotent registrar. Values are validated, then substituted without shell parsing."""
    scheme = "command"

    def __init__(self, cmd_template=None, id_pattern=r'^[\w./:-]+$', argv=None, project=None):
        self.cmd_template = cmd_template
        self.argv = list(argv) if argv else None
        self.id_re = re.compile(id_pattern)
        self.project = project or None

    def _needs_project(self):
        parts = self.argv if self.argv else [self.cmd_template or ""]
        return any("{project}" in p for p in parts)

    def register(self, ids, id_pattern=None, project=None):
        pat = re.compile(id_pattern) if id_pattern else self.id_re
        good = [i for i in ids if pat.match(i)]
        bad = [i for i in ids if not pat.match(i)]
        base = {"adapter": "command", "requested": list(ids), "rejected": bad}
        if not good:
            return {**base, "registered": [], "ok": False, "note": "no id matched the scheme pattern"}
        proj = project or self.project
        if self._needs_project():
            if not proj:
                return {**base, "ok": False, "note": "the registrar needs a project: pass --project or set [reference].project"}
            if not PROJECT_RE.match(proj):
                return {**base, "ok": False, "note": f"project {proj!r} is not a plain folder name"}
        if self.argv:
            cmd = []
            for part in self.argv:
                if part == "{ids}":
                    cmd.extend(good)
                else:
                    cmd.append(part.replace("{ids_json}", json.dumps(good)).replace("{project}", proj or ""))
            p = subprocess.run(cmd, shell=False, capture_output=True, text=True, timeout=600)
        else:
            cmd = (self.cmd_template.replace("{ids_json}", shlex.quote(json.dumps(good)))
                   .replace("{ids}", " ".join(shlex.quote(i) for i in good))
                   .replace("{project}", shlex.quote(proj or "")))
            p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
        return {**base, "submitted": good, "project": proj, "returncode": p.returncode,
                "stdout_tail": "\n".join(p.stdout.splitlines()[-12:]),
                "stderr_tail": "\n".join(p.stderr.splitlines()[-6:]), "ok": p.returncode == 0}


def build(cfg):
    r = cfg.get("reference", {})
    if r.get("adapter", "none") == "command" and (r.get("register_argv") or r.get("register_cmd")):
        return CommandReference(r.get("register_cmd"), r.get("id_pattern", r'^[\w./:-]+$'),
                                argv=r.get("register_argv"), project=r.get("project"))
    return NoneReference()
