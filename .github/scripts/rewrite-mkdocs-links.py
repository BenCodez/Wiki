#!/usr/bin/env python3
"""Rewrite staged Wiki.js page links to MkDocs source-file links."""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path


# Convert canonical v3 paths to the existing URLs in the published mirror.
MIRROR_PATHS = json.loads(Path(__file__).with_name("mirror-paths.json").read_text())


MARKDOWN_LINK = re.compile(r"(?P<prefix>!?\[[^\]]*\]\()(?P<target><[^>]+>|[^)\s]+)(?P<suffix>\))")


def rewrite_link(match: re.Match[str], source: Path, root: Path) -> str:
    target = match.group("target")
    if target.startswith("<") and target.endswith(">"):
        return match.group(0)

    path, marker, remainder = target.partition("#")
    path, query_marker, query = path.partition("?")
    if not path or path.startswith(("#", "?")) or "://" in path or path.startswith("mailto:"):
        return match.group(0)

    if path.startswith("/en/"):
        path = path[3:]
    if path.startswith("/"):
        mapped = MIRROR_PATHS.get(path[1:] + ".md")
        if mapped:
            path = "/" + mapped[:-3]
    if path.startswith("/"):
        candidate = (root / path.lstrip("/")).resolve()
    else:
        candidate = (source.parent / path).resolve()

    try:
        candidate.relative_to(root)
    except ValueError:
        return match.group(0)

    if not candidate.suffix and candidate.with_suffix(".md").is_file():
        candidate = candidate.with_suffix(".md")
    elif not candidate.is_file():
        return match.group(0)

    rewritten = os.path.relpath(candidate, source.parent).replace(os.sep, "/")
    if query_marker:
        rewritten += query_marker + query
    if marker:
        rewritten += marker + remainder
    return match.group("prefix") + rewritten + match.group("suffix")


def rewrite_file(path: Path, root: Path) -> int:
    original = path.read_text(encoding="utf-8")
    count = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal count
        rewritten = rewrite_link(match, path, root)
        if rewritten != match.group(0):
            count += 1
        return rewritten

    rewritten = MARKDOWN_LINK.sub(replace, original)
    if rewritten != original:
        path.write_text(rewritten, encoding="utf-8")
    return count


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Rewrite staged Wiki.js links for MkDocs."
    )
    parser.add_argument("root", type=Path, help="Staged documentation directory")
    args = parser.parse_args()
    root = args.root.resolve()

    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    files_changed = 0
    links_rewritten = 0
    for path in sorted(root.rglob("*.md")):
        count = rewrite_file(path, root)
        if count:
            files_changed += 1
            links_rewritten += count

    print(
        f"Rewrote {links_rewritten} staged Markdown link(s) "
        f"in {files_changed} file(s) for MkDocs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
