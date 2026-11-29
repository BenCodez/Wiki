#!/usr/bin/env python3
"""Prepare or verify command docs using immutable public VotingPlugin source."""
import argparse
from collections.abc import Callable
import json
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen

from generate_command_reference import generate

GITHUB = "https://api.github.com/repos/BenCodez/VotingPlugin"
SOURCE = "https://raw.githubusercontent.com/BenCodez/VotingPlugin"
JAVA = "VotingPlugin/src/main/java/com/bencodez/votingplugin"
JENKINS = "https://bencodez.com/job/VotingPlugin"
BUILD_FIELDS = "?tree=number,result,building,actions%5BlastBuiltRevision%5BSHA1%5D%5D"
PAGES = {
    "release": "VotingPlugin/Commands-From-Source.md",
    "development": "VotingPlugin/Commands-Development.md",
}
LINK = "Development users can see the [development build command tables](/VotingPlugin/Commands-Development)."
ANCHOR = "For a versioned lookup table, see the [released command tables](/VotingPlugin/Commands-From-Source)."


def fetch(url):
    request = Request(url, headers={"User-Agent": "BenCodez-Wiki-command-reference/1.0"})
    with urlopen(request, timeout=25) as response:
        return response.read(2_000_001).decode("utf-8")


def require_sha(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Expected a full VotingPlugin source commit")
    return value


def check_release(release):
    tag = release.get("tag_name")
    if (not isinstance(tag, str) or not re.fullmatch(r"v?[0-9]+(?:\.[0-9]+){1,2}", tag)
            or release.get("draft") is not False or release.get("prerelease") is not False):
        raise ValueError("Expected a stable published VotingPlugin release")
    return tag


def resolve_release(tag):
    ref = "refs/tags/" + tag
    output = subprocess.check_output(
        ["git", "ls-remote", "--exit-code", "https://github.com/BenCodez/VotingPlugin.git",
         ref, ref + "^{}"], text=True, timeout=30)
    refs = {name: sha for sha, name in (line.split() for line in output.splitlines())}
    return require_sha(refs.get(ref + "^{}") or refs.get(ref))


def parse_build(data):
    number = data.get("number")
    if type(number) is not int or number < 1 or data.get("building") is not False or data.get("result") != "SUCCESS":
        raise ValueError("Expected a successful, completed Jenkins development build")
    revisions = {action["lastBuiltRevision"]["SHA1"] for action in data.get("actions", [])
                 if "lastBuiltRevision" in action}
    if len(revisions) != 1:
        raise ValueError("Jenkins did not identify exactly one source revision")
    return {"build": number, "commit": require_sha(revisions.pop())}


def verify_build(pin, getter):
    build = pin.get("build")
    if type(build) is not int or build < 1:
        raise ValueError("Invalid Jenkins build number")
    actual = parse_build(json.loads(getter(f"{JENKINS}/{build}/api/json{BUILD_FIELDS}")))
    if actual != pin:
        raise ValueError("Jenkins build does not match the pinned source commit")


def render_page(track, pin, getter: Callable = fetch):
    commit = require_sha(pin["commit"])
    base = f"{SOURCE}/{commit}/{JAVA}"
    loader = getter(f"{base}/commands/CommandLoader.java")
    if len(loader) > 2_000_000:
        raise ValueError("Unexpected command source size")
    streak = (getter(f"{base}/streaks/VoteStreaksCommand.java")
              if re.search(r"\bVoteStreaksCommand\.register\(", loader) else None)
    development = (pin["build"], commit) if track == "development" else None
    return generate(loader, pin.get("version", ""), streak, development)


def compare_development(old, new):
    # Ignore Jenkins provenance when none of the documented commands changed.
    heading = "## Administrator commands"
    return old.partition(heading)[2] == new.partition(heading)[2]


def prepare(track, root, getter: Callable = fetch):
    manifest = root / ".github" / "command-reference" / f"{track}.json"
    page = root / PAGES[track]
    if track == "release":
        tag = check_release(json.loads(getter(f"{GITHUB}/releases/latest")))
        pin = {"version": tag, "commit": resolve_release(tag)}
    else:
        pin = parse_build(json.loads(getter(f"{JENKINS}/lastStableBuild/api/json{BUILD_FIELDS}")))

    old = json.loads(manifest.read_text()) if manifest.exists() else None
    if old == pin and page.exists():
        return None
    if track == "development" and old and pin["build"] <= old["build"]:
        raise ValueError("Jenkins returned an older or changed build; refusing to replace the published snapshot")

    rendered = render_page(track, pin, getter)
    if track == "development" and page.exists() and compare_development(page.read_text(), rendered):
        return None
    if track == "development":
        verify_build(pin, getter)
        index = root / "VotingPlugin" / "Commands-&-Permissions.md"
        text = index.read_text()
        if LINK not in text:
            if text.count(ANCHOR) != 1:
                raise ValueError("Could not locate the command reference landing link")
            index.write_text(text.replace(ANCHOR, ANCHOR + "\n\n" + LINK))
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(pin, indent=2) + "\n")
    page.write_text(rendered)
    return pin


def verify(track, root, getter: Callable = fetch, check_build=False):
    manifest = root / ".github" / "command-reference" / f"{track}.json"
    page = root / PAGES[track]
    if track == "development" and not manifest.exists() and not page.exists():
        return
    pin = json.loads(manifest.read_text())
    if track == "release":
        tag = pin["version"]
        if (not isinstance(tag, str) or not re.fullmatch(r"v?[0-9]+(?:\.[0-9]+){1,2}", tag)
                or check_release(json.loads(getter(f"{GITHUB}/releases/tags/{tag}"))) != tag
                or resolve_release(tag) != pin["commit"]):
            raise ValueError("Public release tag does not match the pinned commit")
    elif check_build:
        verify_build(pin, getter)
    if page.read_text() != render_page(track, pin, getter):
        raise ValueError(f"{page} does not match the pinned source")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("verify", "prepare"))
    parser.add_argument("track", choices=PAGES)
    parser.add_argument("--check-build", action="store_true",
                        help="Validate a changed development pin against its numbered Jenkins build")
    args = parser.parse_args()
    if args.action == "verify":
        verify(args.track, Path("."), check_build=args.check_build)
    else:
        pin = prepare(args.track, Path("."))
        if pin:
            print(pin.get("version", pin.get("build")))


if __name__ == "__main__":
    main()
