#!/usr/bin/env python3
"""Generate command and PlaceholderAPI snapshots from a successful Jenkins build."""
import argparse
from collections.abc import Callable
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

from generate_command_reference import generate
from generate_placeholder_reference import generate as generate_placeholders

SOURCE = "https://raw.githubusercontent.com/BenCodez/VotingPlugin"
JAVA = "VotingPlugin/src/main/java/com/bencodez/votingplugin"
JENKINS = "https://bencodez.com/job/VotingPlugin"
BUILD_FIELDS = "?tree=number,result,building,actions%5BlastBuiltRevision%5BSHA1%5D%5D"
PAGES = ("Commands-Development.md", "PlaceholderAPI-Development.md")


def fetch(url):
    request = Request(url, headers={"User-Agent": "BenCodez-Wiki-development-reference/1.0"})
    with urlopen(request, timeout=25) as response:
        content = response.read(2_000_001)
    if len(content) > 2_000_000:
        raise ValueError("Unexpected upstream response size")
    return content.decode("utf-8")


def require_sha(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Expected a full VotingPlugin source commit")
    return value


def parse_build(data):
    number = data.get("number")
    if type(number) is not int or number < 1 or data.get("building") is not False or data.get("result") != "SUCCESS":
        raise ValueError("Expected a successful, completed Jenkins development build")
    revisions = {action["lastBuiltRevision"]["SHA1"] for action in data.get("actions", [])
                 if "lastBuiltRevision" in action}
    if len(revisions) != 1:
        raise ValueError("Jenkins did not identify exactly one source revision")
    return {"build": number, "commit": require_sha(revisions.pop())}


def latest_build(getter):
    latest = parse_build(json.loads(getter(f"{JENKINS}/lastStableBuild/api/json{BUILD_FIELDS}")))
    build = latest["build"]
    exact = parse_build(json.loads(getter(f"{JENKINS}/{build}/api/json{BUILD_FIELDS}")))
    if exact != latest:
        raise ValueError("Jenkins build does not match its advertised source commit")
    return exact


def render_commands(base, pin, getter):
    loader = getter(f"{base}/commands/CommandLoader.java")
    streak = (getter(f"{base}/streaks/VoteStreaksCommand.java")
              if re.search(r"\bVoteStreaksCommand\.register\(", loader) else None)
    return generate(loader, "", streak, (pin["build"], pin["commit"]))


def snapshot(output: Path, getter: Callable = fetch):
    pin = latest_build(getter)
    base = f"{SOURCE}/{pin['commit']}/{JAVA}"
    commands = render_commands(base, pin, getter)
    placeholders = generate_placeholders(getter(f"{base}/placeholders/PlaceHolders.java"), pin)
    output.mkdir(parents=True, exist_ok=True)
    (output / "Commands-Development.md").write_text(commands, encoding="utf-8")
    (output / "PlaceholderAPI-Development.md").write_text(placeholders, encoding="utf-8")
    (output / "development.json").write_text(json.dumps(pin, indent=2) + "\n", encoding="utf-8")
    return pin["build"]


def stage_pages(snapshot_dir: Path, wiki: Path):
    # Read and check all expected pages before changing any wiki file.
    pages = {}
    for name in PAGES:
        original = (snapshot_dir / name).read_text(encoding="utf-8")
        front, separator, body = original[4:].partition("\n---\n")
        if (not original.startswith("---\n") or not separator
                or "\npublished: false\n" not in front + "\n"
                or "> **Development only:**" not in body):
            raise ValueError(f"Invalid generated development page: {name}")
        pages[name] = "---\n" + front.replace("\npublished: false", "\npublished: true", 1) + separator + body
    for name, content in pages.items():
        (wiki / name).write_text(content, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output-directory", type=Path)
    mode.add_argument("--stage-pages-from", type=Path, help="Stage only the fixed development pages in VotingPlugin/")
    args = parser.parse_args()
    if args.stage_pages_from:
        stage_pages(args.stage_pages_from, Path("VotingPlugin"))
    else:
        print(snapshot(args.output_directory))


if __name__ == "__main__":
    main()
