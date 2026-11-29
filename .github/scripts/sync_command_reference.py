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
from generate_placeholder_reference import generate as generate_placeholders

GITHUB = "https://api.github.com/repos/BenCodez/VotingPlugin"
SOURCE = "https://raw.githubusercontent.com/BenCodez/VotingPlugin"
JAVA = "VotingPlugin/src/main/java/com/bencodez/votingplugin"
JENKINS = "https://bencodez.com/job/VotingPlugin"
BUILD_FIELDS = "?tree=number,result,building,actions%5BlastBuiltRevision%5BSHA1%5D%5D"
PAGES = {
    "release": "VotingPlugin/Commands-From-Source.md",
    "development": "VotingPlugin/Commands-Development.md",
}
PLACEHOLDER_PAGES = {
    "release": "VotingPlugin/PlaceholderAPI-Released.md",
    "development": "VotingPlugin/PlaceholderAPI-Development.md",
}
LINK = "Development users can see the [development build command tables](/VotingPlugin/Commands-Development)."
ANCHOR = "For a versioned lookup table, see the [released command tables](/VotingPlugin/Commands-From-Source)."
PAPI_ANCHOR = "See the [released PlaceholderAPI reference](/VotingPlugin/PlaceholderAPI-Released) for generated identifiers."
PAPI_LINK = "Development users can see the [development PlaceholderAPI reference](/VotingPlugin/PlaceholderAPI-Development)."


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


def render_placeholder_page(pin, getter: Callable = fetch):
    commit = require_sha(pin["commit"])
    source = getter(f"{SOURCE}/{commit}/{JAVA}/placeholders/PlaceHolders.java")
    if len(source) > 2_000_000:
        raise ValueError("Unexpected placeholder source size")
    return generate_placeholders(source, pin)


def compare_development(old, new, heading="## Administrator commands"):
    # Ignore Jenkins provenance when none of the documented commands changed.
    old_body, new_body = old.partition(heading), new.partition(heading)
    return bool(old_body[1] and new_body[1]) and old_body[2] == new_body[2]


def add_link(index, anchor, link):
    text = index.read_text()
    if link in text:
        return
    if text.count(anchor) != 1:
        raise ValueError("Could not locate the reference landing link: " + str(index))
    index.write_text(text.replace(anchor, anchor + "\n\n" + link))


def prepare(track, root, getter: Callable = fetch):
    manifest = root / ".github" / "command-reference" / f"{track}.json"
    page = root / PAGES[track]
    placeholders = root / PLACEHOLDER_PAGES[track]
    if track == "release":
        tag = check_release(json.loads(getter(f"{GITHUB}/releases/latest")))
        pin = {"version": tag, "commit": resolve_release(tag)}
    else:
        pin = parse_build(json.loads(getter(f"{JENKINS}/lastStableBuild/api/json{BUILD_FIELDS}")))

    old = json.loads(manifest.read_text()) if manifest.exists() else None
    if old == pin and page.exists() and placeholders.exists():
        return None
    if track == "development" and old and pin != old and pin["build"] <= old["build"]:
        raise ValueError("Jenkins returned an older or changed build; refusing to replace the published snapshot")

    rendered = render_page(track, pin, getter)
    rendered_placeholders = render_placeholder_page(pin, getter)
    if (track == "development" and page.exists() and placeholders.exists()
            and compare_development(page.read_text(), rendered)
            and compare_development(placeholders.read_text(), rendered_placeholders, "## Registered identifiers")):
        return None
    if track == "development":
        verify_build(pin, getter)
        add_link(root / "VotingPlugin/Commands-&-Permissions.md", ANCHOR, LINK)
        add_link(root / "VotingPlugin/PlaceHolderAPI-placeholders.md", PAPI_ANCHOR, PAPI_LINK)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(pin, indent=2) + "\n")
    page.write_text(rendered)
    placeholders.write_text(rendered_placeholders)
    return pin


def verify(track, root, getter: Callable = fetch, check_build=False, allow_legacy_development=False):
    manifest = root / ".github" / "command-reference" / f"{track}.json"
    page = root / PAGES[track]
    placeholders = root / PLACEHOLDER_PAGES[track]
    if track == "development" and not any(item.exists() for item in (manifest, page, placeholders)):
        if check_build:
            raise ValueError("The pinned development snapshot was removed")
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
    if track == "development" and allow_legacy_development and not check_build and not placeholders.exists():
        # A previously merged command-only snapshot is completed by the next proposal.
        return
    if placeholders.read_text() != render_placeholder_page(pin, getter):
        raise ValueError(f"{placeholders} does not match the pinned source")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("verify", "prepare"))
    parser.add_argument("track", choices=PAGES)
    parser.add_argument("--check-build", action="store_true",
                        help="Validate a changed development pin against its numbered Jenkins build")
    parser.add_argument("--allow-legacy-development", action="store_true",
                        help="Allow a dev pin from a base containing only command documentation")
    args = parser.parse_args()
    if args.action == "verify":
        verify(args.track, Path("."), check_build=args.check_build,
               allow_legacy_development=args.allow_legacy_development)
    else:
        pin = prepare(args.track, Path("."))
        if pin:
            print(pin.get("version", pin.get("build")))


if __name__ == "__main__":
    main()
