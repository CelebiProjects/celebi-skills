"""Read-only checks for a Celebi analysis project. Standard library only."""
import argparse
import ast
import json
from pathlib import Path
import re
import sys

CONTAINERS = {"project", "directory"}
OBJECTS = {"directory", "task", "algorithm"}
INFRA = {".celebi-env", ".celebi-workaround", ".git", ".gitignore", ".gitattributes"}
SOURCE = {".py", ".sh", ".bash", ".zsh", ".c", ".cc", ".cpp", ".cxx", ".h",
          ".hpp", ".r", ".jl", ".yaml", ".yml", ".toml", ".json", ".ipynb"}
ABS = re.compile(r"""(?:^|[\s"'=(,:])(?:[A-Za-z]:[\\/]|/(?![/*>\s])|~/|\$\{?HOME\}?/)""")
IMP = re.compile(r"""(?i)(?:\bimp(?:[0-9a-f]{7,32}\b|\{)|\.celebi/impressions?/|\bimpression[_-]?(?:uuid|id)?\b\s*[:=(]|\b[0-9a-f]{32}\b|\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b)""")
RNG = re.compile(r"""\b(?:TRandom3?\s*\(\s*(?:0\s*)?\)|random_device|srand\s*\(\s*time|RANDOM\b)""")


def kind(path):
    config = path / ".celebi" / "config.json"
    if path.is_symlink() or not path.is_dir() or not config.is_file():
        return None
    data = json.loads(config.read_text(encoding="utf-8"))
    return data.get("object_type") if isinstance(data, dict) else None


def python_rng(tree):
    imports = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for item in node.names:
                imports[item.asname or item.name.split(".")[0]] = (
                    item.name if item.asname else item.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            for item in node.names:
                imports[item.asname or item.name] = f"{node.module}.{item.name}"

    def resolve(node):
        if isinstance(node, ast.Name):
            return imports.get(node.id, node.id)
        if isinstance(node, ast.Attribute):
            return resolve(node.value) + "." + node.attr
        return ""

    seeded = set()
    for call in sorted((n for n in ast.walk(tree) if isinstance(n, ast.Call)),
                       key=lambda n: (n.lineno, n.col_offset)):
        name = resolve(call.func)
        module, _, method = name.rpartition(".")
        seed = next((kw.value for kw in call.keywords if kw.arg in {"seed", "x", "a", "s"}),
                    call.args[0] if call.args else None)
        missing = seed is None or (isinstance(seed, ast.Constant) and seed.value is None)
        if module in {"random", "numpy.random"}:
            if method in {"seed", "Random", "RandomState", "default_rng", "SeedSequence",
                          "PCG64", "MT19937", "Philox", "SFC64"}:
                if missing:
                    yield call.lineno, "missing explicit seed in " + name
                if method == "seed":
                    (seeded.discard if missing else seeded.add)(module)
            elif method == "SystemRandom" or (module not in seeded and method not in
                    {"Generator", "get_state", "getstate", "setstate", "set_state"}):
                yield call.lineno, "verify deterministic RNG for " + name
        elif method in {"train_test_split", "sample", "shuffle"} and module != "random":
            if not any(k.arg in {"random_state", "seed", "generator"} and not
                       (isinstance(k.value, ast.Constant) and k.value.value is None)
                       for k in call.keywords):
                yield call.lineno, "verify seeded sampling or shuffle"


def source_checks(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".py":
        try:
            tree = ast.parse(text)
        except SyntaxError as exc:
            yield exc.lineno, "Python parse failed"
            return
        yield from python_rng(tree)
        fragments = {part for item in ast.walk(tree) if isinstance(item, ast.JoinedStr)
                     for part in item.values}
        for node in ast.walk(tree):
            if isinstance(node, ast.JoinedStr):
                value = "".join(part.value if isinstance(part, ast.Constant) else "{}"
                                for part in node.values)
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and node not in fragments:
                value = node.value
            else:
                continue
            if ABS.search(value):
                yield node.lineno, "possible absolute path"
            if IMP.search(value):
                yield node.lineno, "check direct impression reference"
        return
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("# ", "//")):
            continue
        for pattern, reason in [(ABS, "possible absolute path"), (IMP, "check direct impression reference"),
                                (RNG, "verify deterministic seed")]:
            if pattern.search(line):
                yield number, reason


def scan(folder, container=True, root=True):
    for entry in sorted(folder.iterdir()):
        if entry.name == ".celebi" or (root and entry.name in INFRA):
            continue
        if entry.name == "README.md" and entry.is_file() and not entry.is_symlink():
            continue
        if container:
            obj = kind(entry)
            if obj not in OBJECTS:
                yield entry, 0, "unmanaged entry outside a Task or Algorithm"
            else:
                yield from scan(entry, obj in CONTAINERS, False)
        elif entry.is_symlink():
            yield entry, 0, "verify portable source link"
        elif entry.is_dir():
            yield from scan(entry, False, False)
        elif entry.is_file() and entry.suffix.lower() in SOURCE:
            for line, reason in source_checks(entry):
                yield entry, line, reason


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    root = parser.parse_args().project.resolve()
    count = 0
    try:
        if kind(root) != "project":
            parser.error("expected a Celebi project root")
        for path, line, reason in scan(root):
            print(f"{path.relative_to(root)}:{line}: {reason}")
            count += 1
    except (OSError, ValueError) as exc:
        print(f"Scan failed: {exc}", file=sys.stderr)
        return 2
    print(f"{count} automated finding(s). Manual review still required.")
    return int(bool(count))


if __name__ == "__main__":
    sys.exit(main())
