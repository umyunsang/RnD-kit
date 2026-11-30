"""Asset location + `rnd init` bootstrap (spec-kit style).

Copies the constitution, slash commands, skills and templates into a target
project so the `/r.*` workflow is available there — the same move as
`specify init`. Works both from an installed wheel (assets bundled under
`rnd_kit/assets/`) and from a source checkout (assets at the repo root).
"""
from __future__ import annotations
import os, shutil
from pathlib import Path

ASSET_DIRS = ["skills", "commands", "memory", "templates", "scripts", ".claude-plugin"]
ASSET_FILES = ["rnd.toml"]

def assets_root() -> Path:
    """Locate the bundled assets: installed wheel first, then source checkout."""
    try:
        from importlib.resources import files
        cand = Path(str(files("rnd_kit"))) / "assets"
        if (cand / "skills").is_dir():
            return cand
    except Exception:
        pass
    # source checkout: src/rnd_kit/bootstrap.py -> repo root
    repo = Path(__file__).resolve().parents[2]
    if (repo / "skills").is_dir():
        return repo
    raise FileNotFoundError("RnD-kit assets not found (neither bundled nor at repo root)")

def _copytree(src: Path, dst: Path) -> int:
    n = 0
    for root, _dirs, filenames in os.walk(src):
        rel = Path(root).relative_to(src)
        (dst / rel).mkdir(parents=True, exist_ok=True)
        for fn in filenames:
            shutil.copy2(Path(root) / fn, dst / rel / fn)
            n += 1
    return n

def init_project(target: str, force: bool = False) -> dict:
    """Drop RnD-kit into <target>: commands+skills into .claude/, the rest into .rnd-kit/."""
    root = assets_root()
    tgt = Path(target).expanduser().resolve()
    tgt.mkdir(parents=True, exist_ok=True)
    report = {"target": str(tgt), "copied": {}}

    # Claude Code picks up project-local commands and skills here.
    report["copied"]["commands"] = _copytree(root / "commands", tgt / ".claude" / "commands")
    report["copied"]["skills"] = _copytree(root / "skills", tgt / ".claude" / "skills")

    # The methodology layer lives in .rnd-kit/ (constitution, templates, shared scripts).
    kit = tgt / ".rnd-kit"
    for d in ["memory", "templates", "scripts"]:
        report["copied"][d] = _copytree(root / d, kit / d)
    for fn in ASSET_FILES:                       # the adapter config lands where the agent edits it
        src = root / fn
        if src.is_file():
            import shutil as _sh; _sh.copy2(src, kit / fn); report["copied"][fn] = 1
    return report
