#!/usr/bin/env python3
"""Keep published mirror URLs stable when the Wiki.js storage filenames change."""
import json
import sys
from pathlib import Path

staging = Path(sys.argv[1]).resolve()
mapping = json.loads(Path(__file__).with_name("mirror-paths.json").read_text())
for current, published in mapping.items():
    source, target = staging / current, staging / published
    if not source.exists():
        continue
    if target.exists():
        raise ValueError(f"Conflicting mirror paths: {current} and {published}")
    target.parent.mkdir(parents=True, exist_ok=True)
    source.rename(target)
# As in v2, the repository landing document is excluded from both mirrors.
readme = staging / "README.md"
if readme.exists():
    readme.unlink()
