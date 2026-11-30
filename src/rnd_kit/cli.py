"""rnd — the RnD-kit command line.

  rnd init <project>   bootstrap the /r.* workflow into a project (spec-kit style)
  rnd observe          derive the frontier from the Obsidian wiki graph (r_state)
  rnd check ...        run the analyze+run gate on a node (r_gate)
  rnd citation ...     Reference-F1 citation-integrity gate (r_citation_f1)
  rnd ledger ...       schema-validating evidence-ledger validate/append (r_ledger)
  rnd doctor           verify every dependency is installed
  rnd where            print the bundled constitution/workflow/templates paths
  rnd version
"""
from __future__ import annotations
import argparse, importlib, subprocess, sys
from pathlib import Path
from . import __version__
from . import bootstrap

def _assets_scripts() -> Path:
    return bootstrap.assets_root() / "scripts"

def _run_script(name: str, argv: list[str]) -> int:
    script = _assets_scripts() / name
    return subprocess.call([sys.executable, str(script), *argv])

def cmd_init(a):
    rep = bootstrap.init_project(a.project, force=a.force)
    print(f"RnD-kit initialized in {rep['target']}")
    for k, v in rep["copied"].items():
        print(f"  {k:10s} {v} files")
    print("\nNext: open the project and run /r.constitution, then /r.observe.")
    return 0

def cmd_observe(a):
    return _run_script("r_state.py", a._extras)

def cmd_check(a):
    return _run_script("r_gate.py", a._extras)

def cmd_citation(a):
    return _run_script("r_citation_f1.py", a._extras)

def cmd_ledger(a):
    return _run_script("r_ledger.py", a._extras)

def cmd_where(a):
    root = bootstrap.assets_root()
    print(f"assets       {root}")
    print(f"constitution {root / 'memory' / 'research-constitution.md'}")
    print(f"workflow     {root / 'memory' / 'research-workflow.md'}")
    print(f"templates    {root / 'templates'}")
    return 0

def cmd_doctor(a):
    ok = True
    print(f"RnD-kit {__version__}  (python {sys.version.split()[0]})")
    for mod in ["yaml", "requests"]:
        try:
            m = importlib.import_module(mod)
            print(f"  [ok] {mod} {getattr(m, '__version__', '')}")
        except Exception as e:
            ok = False
            print(f"  [MISSING] {mod}: {e}")
    try:
        root = bootstrap.assets_root()
        for d in bootstrap.ASSET_DIRS:
            present = (root / d).is_dir()
            print(f"  [{'ok' if present else 'MISSING'}] asset dir {d}")
            ok = ok and present
    except Exception as e:
        ok = False
        print(f"  [MISSING] assets: {e}")
    print("All dependencies and assets present." if ok else "Some components are missing (see above).")
    return 0 if ok else 1

def main(argv=None):
    p = argparse.ArgumentParser(prog="rnd", description="RnD-kit: spec-driven autonomous R&D.")
    p.add_argument("-V", "--version", action="version", version=f"rnd-kit {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("init", help="bootstrap the /r.* workflow into a project")
    pi.add_argument("project")
    pi.add_argument("--force", action="store_true")
    pi.set_defaults(func=cmd_init)

    for name, fn, helptxt in [
        ("observe", cmd_observe, "derive the frontier from the wiki graph (extra args pass through to r_state.py)"),
        ("check", cmd_check, "run the analyze+run gate on a node (extra args pass through to r_gate.py)"),
        ("citation", cmd_citation, "Reference-F1 citation-integrity gate (extra args pass through to r_citation_f1.py)"),
        ("ledger", cmd_ledger, "schema-validating ledger validate/append (extra args pass through to r_ledger.py)"),
    ]:
        sp = sub.add_parser(name, help=helptxt)
        sp.set_defaults(func=fn)

    sub.add_parser("doctor", help="verify dependencies and assets").set_defaults(func=cmd_doctor)
    sub.add_parser("where", help="print where the bundled constitution, workflow and templates live").set_defaults(func=cmd_where)

    args, extras = p.parse_known_args(argv)
    args._extras = extras
    return args.func(args)

if __name__ == "__main__":
    raise SystemExit(main())
