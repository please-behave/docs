"""Compare the reference pages with the pinned CLI: its published schemas, its --help and its error messages."""

import json
import os
import re
import subprocess
import sys
import tempfile
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import cast

type Node = dict[str, object]

FILES = Path("src/configuration.md")
COMMANDS = Path("src/cli.md")
PIN = re.compile(r'^"github:please-behave/cli" = "(.+)"$', re.MULTILINE)
IDENTIFIER = re.compile(r"(optionally )?`([a-z_]+)`")
LIMIT = re.compile(r"(?:at most|[Uu]p to|to) (\d+)\b(?! KiB)")

# Heading of the page, number of the table below it, schema and the prefix of the fields in the table.
TABLES = (
    ("Project settings", 0, "configuration/project", ""),
    ("Publish", 0, "configuration/project", ""),
    ("Targets", 0, "configuration/project", "targets."),
    ("Imports", 0, "configuration/project", "imports."),
    ("Adapter imports", 0, "configuration/project", "adapter_imports."),
    ("Fields of every rule", 0, "configuration/rule", ""),
    ("Checks", 0, "configuration/rule", ""),
    ("Reviews", 0, "configuration/rule", ""),
    ("Parameters", 0, "configuration/rule", "parameters.<id>."),
    ("Reasons", 0, "rule-knowledge/rule", ""),
    ("Reasons", 1, "rule-knowledge/ruleset", ""),
    ("Policies", 0, "configuration/policy", ""),
    ("Policies", 1, "configuration/policy-assignment", ""),
)
# Limits that the CLI enforces without stating them as a number in a schema.
OUTSIDE_SCHEMA = {"targets.name", "review.context"}
# The CLI publishes no schema for these files, so the test asks the CLI itself. Each value makes a complete file.
PROBES = {
    "Adapters": (
        "adapter",
        ".please/adapters/probe/adapter.toml",
        {
            "command": '"true"',
            "timeout_seconds": "1",
            "args": "[]",
            "requirements.env": "[]",
            "requirements.executables": "[]",
            "parameters": "{}",
        },
    ),
    "Rule Sets": (
        "rule-set",
        ".please/rulesets/probe/ruleset.toml",
        {"id": '"probe"', "description": '"d"', "run_at": '["check"]', "rules": "[]", "name": '"n"', "version": '"1.0"'},
    ),
}


@dataclass
class Row:
    names: list[str]
    default: str | None
    text: str

    def required(self) -> bool:
        return self.default.startswith("required") if self.default is not None else self.text.startswith("Required")


@dataclass
class Property:
    required: bool | None
    default: object = None
    limits: set[int] = field(default_factory=set)
    choices: list[str] = field(default_factory=list)


def section(page: Path, heading: str) -> str:
    found = re.search(rf"^#+ {re.escape(heading)}\n(.*?)(?=^#+ |\Z)", page.read_text(encoding="utf-8"), re.MULTILINE | re.DOTALL)
    if found is None:
        raise ValueError(f"{page} has no heading '{heading}', which this test reads")
    return found.group(1)


def rows(page: Path, heading: str, table: int = 0) -> list[Row]:
    tables = re.findall(r"(?:^\|.*\n)+", section(page, heading), re.MULTILINE)
    if table >= len(tables):
        raise ValueError(f"{page}, '{heading}': table {table + 1}, which this test reads, is missing")
    result: list[Row] = []
    for line in cast("str", tables[table]).splitlines()[2:]:
        cells = [cell.strip() for cell in line.strip("|").split(" | ")]
        names, *defaults, text = cells
        result.append(Row(re.findall(r"`([^`]+)`", names), defaults[0] if defaults else None, text.strip(" |")))
    return result


class Schemas:
    def __init__(self, directory: Path) -> None:
        self.directory: Path = directory

    def load(self, path: Path) -> Node:
        return cast("Node", json.loads(path.read_text(encoding="utf-8")))

    def resolve(self, node: Node, file: Path) -> tuple[Node, Path]:
        while "$ref" in node:
            name, _, pointer = cast("str", node["$ref"]).partition("#")
            if name == "policy.schema.json":  # The page describes these values once, for policy.toml.
                return {}, file
            file = file.parent / name if name else file
            target = self.load(file)
            for key in pointer.strip("/").split("/") if pointer.strip("/") else []:
                target = cast("Node", target[key])
            node = target | {key: value for key, value in node.items() if key != "$ref"}
        return node, file

    def properties(self, name: str) -> dict[str, Property]:
        file = self.directory / f"{name}.schema.json"
        return dict(self.walk(self.load(file), file, ""))

    def walk(self, node: Node, file: Path, prefix: str) -> Iterator[tuple[str, Property]]:
        node, file = self.resolve(node, file)
        if isinstance(items := node.get("items"), dict):
            yield from self.walk(cast("Node", items), file, prefix)
        if isinstance(others := node.get("additionalProperties"), dict):
            yield from self.walk(cast("Node", others), file, f"{prefix}<id>.")
        for variant in cast("list[Node]", node.get("oneOf", [])):
            for path, found in self.walk(variant, file, prefix):
                found.required = None
                yield path, found
        required = cast("list[str]", node.get("required", []))
        for name, child in cast("dict[str, Node]", node.get("properties", {})).items():
            if name in {"kind", "format"} and not prefix:
                continue
            yield f"{prefix}{name}", self.describe(child, file, required=name in required)
            yield from self.walk(child, file, f"{prefix}{name}.")

    def describe(self, node: Node, file: Path, *, required: bool) -> Property:
        node, file = self.resolve(node, file)
        found = Property(required, node.get("default"))
        while True:
            for key in ("minimum", "maximum", "maxLength", "maxItems"):
                if key in node:
                    found.limits.add(cast("int", node[key]))
            found.choices += cast("list[str]", node.get("enum", []))
            if not isinstance(items := node.get("items"), dict):
                return found
            node, file = self.resolve(cast("Node", items), file)


def documented_fields(schema: str, prefix: str, row: Row) -> Iterator[tuple[str, bool]]:
    for name in row.names:
        yield prefix + name, row.required()
        if row.default is None:
            inner = "<id>." if name == "classes" else ""
            for optional, nested in cast("list[tuple[str, str]]", IDENTIFIER.findall(row.text)):
                if schema != "rule-knowledge/rule" or name != "parameters":
                    yield f"{prefix}{name}.{inner}{nested}", not optional


def compare_row(row: Row, prefix: str, known: dict[str, Property]) -> Iterator[str]:
    numbers = set(map(int, re.findall(r"\d+", row.text)))
    for name in row.names:
        path = prefix + name
        if path not in known:
            continue
        nested = [found for key, found in known.items() if row.default is None and re.fullmatch(rf"{re.escape(path)}\.(<id>\.)?\w+", key)]
        limits = set[int]().union(*(found.limits for found in [known[path], *nested]))
        for limit in sorted(limits - numbers):
            yield f"'{path}' does not state the limit {limit}"
        if path not in OUTSIDE_SCHEMA:
            for limit in sorted(set(map(int, LIMIT.findall(row.text))) - limits):
                yield f"'{path}' states the limit {limit}, which the CLI does not have"
        for choice in known[path].choices:
            if f"`{choice}`" not in row.text:
                yield f"'{path}' does not name the value {choice}"
        yield from compare_default(path, row, known[path].default)


def compare_default(path: str, row: Row, default: object) -> Iterator[str]:
    if row.default is None or row.required():
        return
    literal = re.fullmatch(r"`([\d\[{].*|true|false)`", row.default)
    stated = cast("object", json.loads(literal.group(1))) if literal else None
    if default != stated:
        yield f"'{path}' has the default {row.default}, the CLI has {json.dumps(default)}"


def compare_files(schemas: Schemas) -> Iterator[str]:
    documented: dict[str, dict[str, bool]] = {}
    for heading, table, schema, prefix in TABLES:
        known = schemas.properties(schema)
        for row in rows(FILES, heading, table):
            for path, required in documented_fields(schema, prefix, row):
                documented.setdefault(schema, {})[path] = required
            for problem in compare_row(row, prefix, known):
                yield f"{FILES}, '{heading}': {problem}"
    for schema, fields in documented.items():
        yield from compare_fields(schema, fields, schemas.properties(schema))


def compare_fields(schema: str, fields: dict[str, bool], known: dict[str, Property]) -> Iterator[str]:
    for path in sorted(fields.keys() - known.keys()):
        yield f"{FILES}: '{path}' is not a field in the schema {schema}"
    for path, found in known.items():
        if path in fields:
            if found.required is not None and found.required != fields[path]:
                yield f"{FILES}: '{path}' is {'required' if found.required else 'optional'} in the schema {schema}, the page says otherwise"
        # A waiver names its Rule Set like an assignment, which the page describes.
        elif not any(name.startswith(f"{path}.") for name in fields) and not path.startswith("waivers.rule_set."):
            yield f"{FILES}: '{path}' of the schema {schema} is missing"


class Cli:
    def __init__(self, project: Path) -> None:
        # The program itself, because the mise shim works only below mise.toml.
        which = subprocess.run(["mise", "which", "please"], check=True, capture_output=True, text=True)
        self.program: str = which.stdout.strip()
        self.project: Path = project
        self.environment: dict[str, str] = {name: value for name, value in os.environ.items() if not name.startswith(("PLEASE_", "GIT_"))}
        self.environment["GIT_CONFIG_GLOBAL"] = os.devnull
        self.environment |= {f"XDG_{name}_HOME": str(project / name) for name in ("CONFIG", "CACHE")}
        _ = subprocess.run(["git", "init", "--quiet", "--template="], cwd=project, env=self.environment, check=True)
        config = project / ".please/config.toml"
        config.parent.mkdir()
        _ = config.write_text('kind = "please-behave/project"\nformat = 2\nproject = "probe"\n', encoding="utf-8")

    def run(self, *arguments: str) -> tuple[int, str]:
        command = [self.program, *arguments]
        done = subprocess.run(command, cwd=self.project, env=self.environment, check=False, capture_output=True, text=True)
        return done.returncode, done.stdout + done.stderr

    def rejects(self, kind: str, file: str, values: dict[str, str]) -> str:
        path = self.project / file
        path.parent.mkdir(parents=True, exist_ok=True)
        lines = [f'kind = "please-behave/{kind}"', "format = 2", *(f"{name} = {value}" for name, value in values.items())]
        _ = path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        status, output = self.run("sync", "--yes")
        path.unlink()
        path.parent.rmdir()
        return output if status else ""


def compare_probed(cli: Cli, heading: str) -> Iterator[str]:
    kind, file, values = PROBES[heading]
    documented = {name: row for row in rows(FILES, heading) for name in row.names}
    if missing := documented.keys() ^ values.keys():
        yield f"{FILES}, '{heading}': {', '.join(sorted(missing))} must be both on the page and in PROBES of this test"
        return
    if output := cli.rejects(kind, file, values):
        yield f"{FILES}, '{heading}': the CLI rejects a file with all documented fields: {output.strip()}"
        return
    for parent in sorted({name.rpartition(".")[0] for name in values}):
        prefix = f"{parent}." if parent else ""
        expected = set(re.findall(r"`(\w+)`", cli.rejects(kind, file, values | {f"{prefix}zz": "1"}).partition("expected")[2]))
        stated = {name.removeprefix(prefix).partition(".")[0] for name in documented if name.startswith(prefix)}
        for name in sorted(expected ^ stated):
            yield f"{FILES}, '{heading}': '{prefix}{name}' is {'missing' if name in expected else 'unknown to the CLI'}"
    for name, row in documented.items():
        output = cli.rejects(kind, file, {key: value for key, value in values.items() if key != name})
        if bool(output) != row.required():
            yield f"{FILES}, '{heading}': '{name}' is {'required' if output else 'optional'} in the CLI, the page says otherwise"
        for limit in map(int, LIMIT.findall(row.text)):
            accepted, rejected = (str(size) if values[name].isdigit() else f'"{"a" * size}"' for size in (limit, limit + 1))
            if cli.rejects(kind, file, values | {name: accepted}) or not cli.rejects(kind, file, values | {name: rejected}):
                yield f"{FILES}, '{heading}': '{name}' states the limit {limit}, which the CLI does not have"


def help_commands(cli: Cli, *parents: str) -> Iterator[tuple[str, str]]:
    _, text = cli.run(*parents, "--help")
    commands = re.search(r"^Commands:\n((?:  .*\n)+)", text, re.MULTILINE)
    if commands is None:
        yield " ".join(parents), text
        return
    for name in cast("list[str]", re.findall(r"^  (\w+)", commands.group(1), re.MULTILINE)):
        if name != "help":
            yield from help_commands(cli, *parents, name)


def compare_commands(cli: Cli) -> Iterator[str]:
    texts: dict[str, str] = {}
    for heading in ("Commands", "Options for the server"):
        for row in rows(COMMANDS, heading):
            command = row.names[0].removeprefix("please ").partition(" <")[0]
            texts[command] = f"{texts.get(command, '')} {row.text}"
    for command in cast("list[str]", re.findall(r"^### Options of `please (\w+)`$", COMMANDS.read_text(encoding="utf-8"), re.MULTILINE)):
        texts[command] = f"{texts.get(command, '')} {section(COMMANDS, f'Options of `please {command}`')}"
    known = dict(help_commands(cli))
    for command in sorted(texts.keys() ^ known.keys()):
        yield f"{COMMANDS}: 'please {command}' is {'missing' if command in known else 'unknown to the CLI'}"
    for command in texts.keys() & known.keys():
        options = set(cast("list[str]", re.findall(r"^ +(?:-\w, )?(--[\w-]+)", known[command], re.MULTILINE))) - {"--help", "--no-color"}
        stated = set(cast("list[str]", re.findall(r"`(--[\w-]+)", texts[command])))
        for option in sorted(options ^ stated):
            yield f"{COMMANDS}: '{option}' of 'please {command}' is {'missing' if option in options else 'unknown to the CLI'}"
        choices = cast("list[str]", re.findall(r"\[possible values: (.+?)\]", known[command]))
        defaults = cast("list[str]", re.findall(r"\(default: ([\w-]+)\)", known[command]))
        for value in [*defaults, *(name for names in choices for name in names.split(", "))]:
            if f"`{value}`" not in texts[command]:
                yield f"{COMMANDS}: 'please {command}' does not name the value {value}"


def main() -> int:
    pin = PIN.search(Path("mise.toml").read_text(encoding="utf-8"))
    schemas = Path("vendor/cli-schemas") / (pin.group(1) if pin else "unknown")
    if not schemas.is_dir():
        print(f"{schemas} is missing; run mise run setup", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as directory:
        cli = Cli(Path(directory))
        problems = [
            *compare_files(Schemas(schemas)),
            *(problem for heading in PROBES for problem in compare_probed(cli, heading)),
            *compare_commands(cli),
        ]
    for problem in problems:
        print(problem)
    print(f"{len(problems)} differences between the reference and the CLI")
    return 1 if problems else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (LookupError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:  # No verdict about the pages.
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(2)
