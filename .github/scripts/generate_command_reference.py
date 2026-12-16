#!/usr/bin/env python3
"""Source-only command reference generator. Does not load or modify VotingPlugin."""
import argparse
import html
import json
import re
from pathlib import Path

CONSTRUCTOR = re.compile(r"new\s+(?:Player)?CommandHandler\s*\(")
PERMISSION_VARS = {"adminPerm": "VotingPlugin.Admin", "playerPerm": "VotingPlugin.Player",
                   "modPerm": "VotingPlugin.Mod", "adminPermission": "VotingPlugin.Admin"}
DESCRIPTION_OVERRIDES = {
    ("/av", "MergeOfflineUUIDs (Boolean)"):
        "Server console only. Use false to preview the offline UUID repair and true to apply it.",
    ("/vote", "Shop (Text)"):
        "Buy the identified shop item if eligible; a successful purchase spends vote points.",
}


def split_top_level(text):
    result, at, depth, quote, escaped = [], 0, 0, "", False
    for i, ch in enumerate(text):
        if quote:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == quote:
                quote = ""
        elif ch in ('"', "'"):
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            result.append(text[at:i].strip())
            at = i + 1
    result.append(text[at:].strip())
    return result


def constructor_body(source, start):
    depth, quote, escaped = 0, "", False
    for i in range(start, len(source)):
        ch = source[i]
        if quote:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == quote:
                quote = ""
        elif ch in ('"', "'"):
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return source[start + 1:i]
    raise ValueError("Unclosed CommandHandler constructor")


def expression(text):
    pieces, dynamic = [], False
    for piece in re.split(r"\s+\+\s+", text.strip()):
        if piece.startswith('"') and piece.endswith('"'):
            try:
                pieces.append(json.loads(piece))
            except ValueError:
                dynamic = True
                pieces.append("<expression>")
        elif piece in PERMISSION_VARS:
            pieces.append(PERMISSION_VARS[piece])
        else:
            dynamic = True
            pieces.append("<" + piece.replace("|", "¦").replace("\n", " ") + ">")
    return "".join(pieces), dynamic


def extract(source, filename, root):
    rows = []
    for match in CONSTRUCTOR.finditer(source):
        fields = split_top_level(constructor_body(source, match.end() - 1))
        if len(fields) < 4 or fields[0] != "plugin":
            raise ValueError("Unexpected constructor in " + filename)
        arg_match = re.fullmatch(r"new\s+String\s*\[\s*\]\s*\{(.*)\}", fields[1], re.DOTALL)
        if arg_match:
            parsed = [expression(item) for item in split_top_level(arg_match.group(1)) if item]
            args = " ".join(item[0].split("&", 1)[0] for item in parsed)
            dynamic = any(item[1] for item in parsed)
        else:
            args, dynamic = "<configuration-defined arguments>", True
        permission, dyn_permission = expression(fields[2])
        description, dyn_description = expression(fields[3])
        line = source.count("\n", 0, match.start()) + 1
        rows.append({"root": root(match.start()), "args": args, "permission": permission,
                     "description": description, "dynamic": dynamic or dyn_permission or dyn_description,
                     "filename": filename, "line": line})
    return rows


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ").replace(chr(96), "&#96;")


def render(rows, release, development=None):
    """Generate user-facing administrator tables without implementation links."""
    visible = [row for row in rows if not row["dynamic"]]
    omitted = len(rows) - len(visible)
    marker = chr(96)
    lines = [
        "---",
        f"title: VotingPlugin {release} Command Tables",
        "description: Automatically generated command and permission reference for server administrators",
        "published: true",
        "date: 2026-11-09T00:00:00.000Z",
        "tags:",
        "editor: markdown",
        "dateCreated: 2026-11-09T00:00:00.000Z",
        "---",
        "",
        f"# Commands & Permissions — VotingPlugin {release}",
        "",
        "These tables show representative Bukkit command forms registered by this release.",
        "Where a command has several aliases, the tables show the first form.",
        "Parentheses indicate values to supply, without the parentheses.",
        "The permission column shows the first registered node for each form.",
        "Effective access can also come from inherited permissions and server settings.",
        "See [Commands & Permissions](/VotingPlugin/Commands-&-Permissions) for setup and permission guidance.",
        "",
        "> **Availability:** Some commands depend on server settings, permissions, or",
        "> optional features. Use `/av help`, `/av perms` and `/vote help` on your server",
        "> to confirm what your installed version actually supports.",
        "{.is-info}",
        "",
    ]
    if development is not None:
        build, commit = development
        if type(build) is not int or build < 1 or not re.fullmatch(r"[0-9a-f]{40}", commit):
            raise ValueError("Invalid development build provenance")
        lines[1] = "title: VotingPlugin Development Command Tables"
        lines[3] = "published: false"
        heading = lines.index(f"# Commands & Permissions — VotingPlugin {release}")
        lines[heading:] = [
            "# Commands & Permissions — Development build",
            "",
            f"> **Development only:** These commands come from [Jenkins build #{build}]"
            f"(https://bencodez.com/job/VotingPlugin/{build}/), commit `{commit[:12]}`.",
            "> For a public release, see the [Commands & Permissions guide]"
            "(https://wiki.bencodez.com/en/VotingPlugin/Commands-%26-Permissions).",
            "",
            "These tables show representative Bukkit registrations and their first permission node.",
            "Use your server's help and permission commands to confirm runtime availability.",
            "",
        ]
    for root, heading in (("/av", "Administrator commands (`/av`)"),
                          ("/vote", "Voting commands (`/vote`)")):
        lines.extend(["## " + heading, "",
                      "| Command | Permission | Description |",
                      "|---|---|---|"])
        entries = sorted((row for row in visible if row["root"] == root),
                         key=lambda row: (row["args"].casefold(), row["permission"].casefold()))
        for row in entries:
            syntax = root + (" " + row["args"] if row["args"] else "")
            description = DESCRIPTION_OVERRIDES.get((root, row["args"]), row["description"])
            permission = row["permission"].split("|", 1)[0]
            lines.append("| " + marker + cell(syntax) + marker
                         + " | " + marker + cell(permission) + marker
                         + " | " + cell(html.escape(description, quote=False)
                                         .replace("[", "&#91;").replace("]", "&#93;")) + " |")
        lines.append("")
    lines.extend([
        "## Optional and dynamically configured commands",
        "",
        "The tables show command names that can be determined directly. This generated",
        "snapshot omits " + str(omitted) + " dynamically constructed command templates",
        "rather than displaying Java expressions as usable commands.",
        "Commands registered through configuration, optional integrations, and",
        "other command dispatchers can also differ from these tables.",
        "Some administrator commands require the server console; a permission alone does not make them available in chat.",
        "",
        "For proxy administration (`/votingpluginproxy`), see",
        "[Proxy Setups](https://wiki.bencodez.com/en/VotingPlugin/Proxy-Setups)." if development
        else "[Proxy Setups](/VotingPlugin/Proxy-Setups).",
        "For command access on a running server, use `/av perms` or",
        "`/av permsplayer <player>`.",
        "",
    ])
    return "\n".join(lines)


def generate(loader, release, streak=None, development=None):
    boundary = loader.index("private void loadVoteCommand()")
    rows = extract(loader, "CommandLoader.java", lambda i: "/av" if i < boundary else "/vote")
    if streak is not None:
        rows += extract(streak, "VoteStreaksCommand.java", lambda i: "/vote")
    if len(rows) < 100:
        raise ValueError("Source format changed or too few handlers found")
    return render(rows, release, development)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--loader", required=True, type=Path)
    parser.add_argument("--streak", type=Path)
    parser.add_argument("--release", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+){1,2}", args.release):
        parser.error("--release must be a stable version number")
    output = generate(args.loader.read_text(encoding="utf-8"), args.release,
                      args.streak.read_text(encoding="utf-8") if args.streak else None)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
