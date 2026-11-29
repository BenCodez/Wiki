"""Generate a reviewable inventory of VotingPlugin's PlaceholderAPI registrations."""
import html
import json
import re

from generate_command_reference import constructor_body, split_top_level

REGISTRATION = re.compile(r"\b(?:nonPlayerPlaceholders|placeholders)\s*\.add\s*\(")
CONSTRUCTOR = re.compile(r"new\s+(?:(?:NonPlayer)?PlaceHolder|CalculatingPlaceholder)\s*<[^>]*>\s*\(")
EXECUTION_WRAPPER = re.compile(r"platformOwnedWithOfflineWorkerFallback\s*\(")
JAVA_TOKEN = re.compile(r"""(?P<literal>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|/\*[\s\S]*?\*/|//[^\r\n]*""")
DESCRIPTION = re.compile(r'\.withDescription\(\s*("(?:\\.|[^"\\])*")\s*\)')
FAMILIES = {"voteSite.getKey()": "<site>", "groupId": "<group>", "identifier": "<item>",
            "top.toString()": "<period>"}


def registrations(source):
    source = JAVA_TOKEN.sub(lambda m: m.group("literal") or " ", source)
    rows = {}
    omitted = 0
    for hit in REGISTRATION.finditer(source):
        entry = constructor_body(source, hit.end() - 1).strip()
        wrapper = EXECUTION_WRAPPER.match(entry)
        if wrapper:
            entry = constructor_body(entry, wrapper.end() - 1).strip()
        found = CONSTRUCTOR.match(entry)
        if not found:
            omitted += 1
            continue
        name = split_top_level(constructor_body(entry, found.end() - 1))
        if len(name) != 1:
            omitted += 1
            continue
        arg = re.fullmatch(r'"([a-z][a-z0-9_]*)"(?:\s*\+\s*(.*))?', name[0], re.I | re.S)
        if not arg:
            omitted += 1
            continue
        identifier, family = arg.group(1).lower(), arg.group(2)
        match_type = "Exact identifier"
        if family:
            parameter = FAMILIES.get(family.strip())
            if parameter is None:
                omitted += 1
                continue
            identifier += parameter
            match_type = "Period family" if parameter == "<period>" else "Configured family"
        elif re.search(r"\.useStartsWith\s*\(\s*\)", entry):
            match_type = "Prefix; see notes below"
        description = DESCRIPTION.search(entry)
        summary = json.loads(description.group(1)) if description else ""
        row = (identifier, match_type, summary)
        if identifier in rows and rows[identifier] != row:
            raise ValueError("Conflicting PlaceholderAPI registrations: " + identifier)
        rows[identifier] = row

    if len(rows) < 30:
        raise ValueError("Placeholder registration format changed, or too few rows were found")
    return sorted(rows.values()), omitted


def markdown_text(value):
    return (html.escape(value, quote=False).replace("|", "&#124;").replace("`", "&#96;")
            .replace("[", "&#91;").replace("]", "&#93;").replace("\r", " ").replace("\n", " "))


def generate(source, pin):
    rows, omitted = registrations(source)
    dev = "build" in pin
    label = "Development" if dev else pin["version"]
    lines = [
        "---",
        f"title: VotingPlugin {label} PlaceholderAPI Reference",
        "description: Generated inventory of VotingPlugin PlaceholderAPI registrations",
        "published: true",
        "date: 2026-11-29T00:00:00.000Z",
        "tags:",
        "editor: markdown",
        "dateCreated: 2026-11-29T00:00:00.000Z",
        "---",
        "",
        f"# PlaceholderAPI Reference — VotingPlugin {label}",
        "",
    ]
    if dev:
        build = pin["build"]
        if type(build) is not int or build < 1 or not re.fullmatch("[0-9a-f]{40}", pin["commit"]):
            raise ValueError("Invalid development build provenance")
        lines += [
            f"> **Development only:** This inventory is from [Jenkins build #{build}]"
            f"(https://bencodez.com/job/VotingPlugin/{build}/), commit `{pin['commit'][:12]}`.",
            "> For a public release, use the [released PlaceholderAPI reference](/VotingPlugin/PlaceholderAPI-Released).",
            "{.is-warning}",
            "",
        ]
    lines += [
        "This generated inventory complements the [PlaceholderAPI guide](/VotingPlugin/PlaceHolderAPI-placeholders).",
        "Use that guide for cache modifiers, examples, and the difference between chat and other output paths.",
        "",
        "## Registered identifiers",
        "",
        "| Identifier or pattern | Registration type | Description |",
        "|---|---|---|",
    ]
    for identifier, kind, description in rows:
        token = f"%votingplugin_{identifier}%" if not kind.startswith("Prefix") else f"votingplugin_{identifier}"
        lines.append(f"| `{token}` | {kind} | {markdown_text(description)} |")
    lines += [
        "",
        "## How to read the table",
        "",
        "Replace angle-bracket fields with the appropriate values. For period families, see the main guide for the supported period names.",
        "Prefix rows show the part the plugin matches. Some require a suffix; see the main guide for complete examples.",
        "Some registrations depend on your configuration or server platform.",
        f"The parser omitted {omitted} registration(s) whose identifier could not be determined statically.",
        "",
    ]
    return "\n".join(lines)
