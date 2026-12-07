"""rnd — field-independent core + swappable adapters (rnd.toml).

  rnd init <project>   bootstrap the /r.* workflow into a project
  rnd observe          derive the frontier from the configured state adapter
  rnd citation ...     Reference-F1 over the configured citation scheme
  rnd check ...        the analyze+run gate (bundled stdlib script)
  rnd ledger ...       schema-validating evidence-ledger validate/append
  rnd doctor | where | version
"""
from __future__ import annotations
import argparse, importlib, json, re, subprocess, sys
from pathlib import Path
from . import __version__, bootstrap, config

def _assets_scripts() -> Path:
    return bootstrap.assets_root() / "scripts"

def _run_script(name, argv):
    return subprocess.call([sys.executable, str(_assets_scripts() / name), *argv])

def cmd_init(a):
    rep = bootstrap.init_project(a.project, force=a.force)
    print(f"RnD-kit initialized in {rep['target']}")
    for k, v in rep["copied"].items():
        print(f"  {k:10s} {v} files")
    print("\nEdit .rnd-kit/rnd.toml (the adapter boundary), read the constitution (rnd where), then run /r.observe.")
    return 0

def cmd_observe(a):
    from .core.status import build_state
    cfg = config.load(a.config)
    st = config.state_adapter(cfg)
    state = build_state(st.hypotheses(), st.experiments())
    print(json.dumps(state, ensure_ascii=False, indent=2))
    return 0

def cmd_citation(a):
    from .core.citation import evaluate_from_data
    cfg = config.load(a.config); cad = config.citation_adapter(cfg)
    gold = json.load(open(a.gold, encoding="utf-8"))
    gen = set()
    for src in (a.note, a.ledger):
        if src and Path(src).exists():
            gen |= cad.ids_in(Path(src).read_text(encoding="utf-8", errors="ignore"))
    if a.ledger and Path(a.ledger).exists():
        for line in Path(a.ledger).read_text(encoding="utf-8").splitlines():
            c = line.split("\t")
            if len(c) >= 7 and c[1] == "PAPER" and a.hyp_id in c[6].split(","):
                gen |= cad.ids_in(c[2])
    res = evaluate_from_data(gen, gold.get("P0", []), gold.get("P1", []), cad.normalize)
    res["hyp_id"] = a.hyp_id; res["scheme"] = cad.scheme
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["passed_integrity"] else 2

def cmd_register(a):
    cfg = config.load(a.config); ref = config.reference_adapter(cfg)
    res = ref.register(a.ids, cfg.get("citation", {}).get("id_pattern"), project=a.project)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res.get("ok", res.get("adapter") == "none") else 2

def cmd_check(a):
    return _run_script("r_gate.py", a._extras)

def cmd_ledger(a):
    return _run_script("r_ledger.py", a._extras)

def cmd_where(a):
    root = bootstrap.assets_root()
    for label, p in [("assets", root), ("constitution", root/"memory"/"research-constitution.md"),
                     ("workflow", root/"memory"/"research-workflow.md"), ("templates", root/"templates"),
                     ("config", Path(a.config).resolve())]:
        print(f"{label:12s} {p}")
    return 0

def cmd_doctor(a):
    ok = True; print(f"RnD-kit {__version__}  (python {sys.version.split()[0]})")
    for mod in ("yaml", "requests"):
        try:
            m = importlib.import_module(mod); print(f"  [ok] {mod} {getattr(m,'__version__','')}")
        except Exception as e:
            ok = False; print(f"  [MISSING] {mod}: {e}")
    cfg = config.load(a.config)
    print(f"  [cfg] state={cfg['state']['adapter']} citation={cfg['citation']['scheme']} execution={cfg['execution']['adapter']}")
    try:
        for d in bootstrap.ASSET_DIRS:
            present = (bootstrap.assets_root()/d).is_dir(); ok = ok and present
            print(f"  [{'ok' if present else 'MISSING'}] asset dir {d}")
    except Exception as e:
        ok = False; print(f"  [MISSING] assets: {e}")
    print("All dependencies and assets present." if ok else "Some components missing.")
    return 0 if ok else 1

def main(argv=None):
    p = argparse.ArgumentParser(prog="rnd", description="RnD-kit: field-independent core + swappable adapters.")
    p.add_argument("-V", "--version", action="version", version=f"rnd-kit {__version__}")
    p.add_argument("--config", default="rnd.toml", help="adapter config (default rnd.toml)")
    sub = p.add_subparsers(dest="cmd", required=True)
    pi = sub.add_parser("init"); pi.add_argument("project"); pi.add_argument("--force", action="store_true"); pi.set_defaults(func=cmd_init)
    sub.add_parser("observe").set_defaults(func=cmd_observe)
    pc = sub.add_parser("citation")
    pc.add_argument("--hyp-id", required=True); pc.add_argument("--ledger"); pc.add_argument("--note"); pc.add_argument("--gold", required=True)
    pc.set_defaults(func=cmd_citation)
    pr = sub.add_parser("register"); pr.add_argument("--ids", nargs="+", required=True)
    pr.add_argument("--project", default=None, help="project folder for the registrar (overrides [reference].project)")
    pr.set_defaults(func=cmd_register)
    for name, fn in (("check", cmd_check), ("ledger", cmd_ledger)):
        sp = sub.add_parser(name); sp.set_defaults(func=fn)
    sub.add_parser("where").set_defaults(func=cmd_where)
    sub.add_parser("doctor").set_defaults(func=cmd_doctor)
    args, extras = p.parse_known_args(argv); args._extras = extras
    return args.func(args)

if __name__ == "__main__":
    raise SystemExit(main())
