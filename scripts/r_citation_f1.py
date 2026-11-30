#!/usr/bin/env python3
"""Back-compat shim. The field-independent logic now lives in rnd_kit.core +
rnd_kit.adapters (configured by rnd.toml). This forwards to `rnd citation`."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from rnd_kit.cli import main
raise SystemExit(main(["citation", *sys.argv[1:]]))
