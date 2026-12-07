"""Load rnd.toml: which adapters + their params. Defaults reproduce the original
SmartX/orx/Obsidian behavior, so an un-configured project behaves as before."""
from __future__ import annotations
import os
try:
    import tomllib
except ModuleNotFoundError:
    tomllib = None

DEFAULT = {
    "state": {"adapter": "obsidian", "base": os.environ.get("RND_WIKI_BASE", ""),
              "hyp_subdir": "가설", "mirror_subdir": "실험/ORX", "hyp_folder_token": "가설"},
    "citation": {"scheme": "arxiv"},
    "execution": {"adapter": "orx"},
    "vocab": {"path": ""},
    "reference": {"adapter": "none", "register_cmd": "", "register_argv": [], "project": "", "id_pattern": r"^[\w./:-]+$"},
}

def load(path="rnd.toml"):
    cfg = {k: dict(v) for k, v in DEFAULT.items()}
    if tomllib and os.path.exists(path):
        with open(path, "rb") as f:
            user = tomllib.load(f)
        for sec, vals in user.items():
            cfg.setdefault(sec, {}).update(vals)
    if os.environ.get("RND_WIKI_BASE"):
        cfg["state"]["base"] = os.environ["RND_WIKI_BASE"]
    return cfg

def state_adapter(cfg):
    from .adapters.obsidian import ObsidianState
    s = cfg["state"]
    if s["adapter"] != "obsidian":
        raise SystemExit(f"unknown state adapter {s['adapter']!r}")
    if not s.get("base"):
        raise SystemExit("set [state].base in rnd.toml or RND_WIKI_BASE")
    return ObsidianState(s["base"], s.get("hyp_subdir", "가설"), s.get("mirror_subdir", "실험/ORX"),
                         s.get("hyp_folder_token", "가설"))

def citation_adapter(cfg):
    from .adapters.citation import get
    return get(cfg["citation"]["scheme"])

def reference_adapter(cfg):
    from .adapters.reference import build
    return build(cfg)

def execution_adapter(cfg):
    from .adapters.execution_orx import OrxExecution
    return OrxExecution()
