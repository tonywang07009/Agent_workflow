"""Read-only checkpoint inputs for the project workflow."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys


PROTOTYPE_HEADING = "## New module prototypes"
MODULE_ENTRY = re.compile(r"- ([a-zA-Z][a-zA-Z0-9_-]*): `([^`]+)`")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def scoped_path(root: Path, name: str) -> Path:
    relative = Path(name)
    if relative.is_absolute() or ".." in relative.parts or relative.as_posix() != name:
        raise ValueError(f"Expected a project-relative path: {name}")
    path = root / relative
    if not path.resolve().is_relative_to(root):
        raise ValueError(f"Path is outside the project: {name}")
    return path


def prototypes(root: Path, design: Path) -> dict[str, list[dict[str, str]]]:
    routes = []
    in_section = False
    seen_heading = False
    modules = set()
    paths = set()
    fence = None

    for line in design.read_text(encoding="utf-8").splitlines():
        match = FENCE.fullmatch(line)
        if fence:
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = None
            continue

        if match:
            fence = match[1]
            continue

        if line.startswith("#"):
            in_section = line == PROTOTYPE_HEADING
            if in_section and seen_heading:
                raise ValueError("Repeated new module prototype section")
            seen_heading |= in_section
            continue

        if not in_section or not line.strip():
            continue

        entry = MODULE_ENTRY.fullmatch(line)
        if entry is None:
            raise ValueError(f"Invalid new module entry: {line}")

        module, destination = entry.groups()
        notebook = scoped_path(root, destination)
        if notebook.suffix != ".ipynb" or (notebook.exists() and not notebook.is_file()):
            raise ValueError(f"Expected a Notebook file: {destination}")

        resolved = notebook.resolve()
        if module in modules or resolved in paths:
            raise ValueError(f"Repeated module or Notebook destination: {line}")

        modules.add(module)
        paths.add(resolved)
        status = "reuse" if notebook.is_file() else "create"
        routes.append({"module": module, "path": destination, "status": status})

    return {"prototypes": routes}


def notebook_cells(source: str) -> list[tuple[str, str]]:
    document = json.loads(source)
    if not isinstance(document, dict) or not isinstance(document.get("cells"), list):
        raise ValueError("Expected a Notebook with a cell list")

    cells = []

    for cell in document["cells"]:
        if not isinstance(cell, dict) or cell.get("cell_type") not in ("code", "markdown", "raw"):
            raise ValueError("Invalid Notebook cell type")

        text = cell.get("source")
        if not isinstance(text, str) and not (
            isinstance(text, list) and all(isinstance(line, str) for line in text)
        ):
            raise ValueError("Expected Notebook cell source text")

        cell_type = cell["cell_type"]
        if cell_type != "raw":
            cells.append((cell_type, "".join(text)))

    return cells


def review(root: Path, base: str, names: list[str], related_readmes: list[str]) -> dict[str, object]:
    notebooks = {name for name in names if Path(name).suffix == ".ipynb"}
    if related_readmes and len(notebooks) != 1:
        raise ValueError("Related README paths require exactly one Notebook in --paths")

    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", f"{base}^{{commit}}"],
        cwd=root, text=True,
    ).strip()
    code_paths = []
    markdown_notebooks = []
    changed_notebooks = []
    readmes = []
    errors = []

    for name in dict.fromkeys(names):
        try:
            path = scoped_path(root, name)
            entry = subprocess.check_output(
                ["git", "ls-tree", "-z", revision, "--", f":(literal){name}"], cwd=root
            )
            previous = subprocess.check_output(
                ["git", "show", f"{revision}:{name}"], cwd=root, encoding="utf-8"
            ) if entry else None
            current = path.read_text(encoding="utf-8") if path.is_file() else None
            if current == previous:
                continue

            if path.suffix == ".ipynb":
                old = notebook_cells('{"cells":[]}' if previous is None else previous)
                new = notebook_cells('{"cells":[]}' if current is None else current)
                if old == new:
                    continue

                old_code = [source for kind, source in old if kind == "code"]
                new_code = [source for kind, source in new if kind == "code"]
                old_markdown = [source for kind, source in old if kind == "markdown"]
                new_markdown = [source for kind, source in new if kind == "markdown"]
                same_code = old_code == new_code
                if not same_code:
                    code_paths.append(name)

                if old_markdown != new_markdown or same_code:
                    markdown_notebooks.append(name)

                changed_notebooks.append(name)
            elif path.suffix in {".py", ".pyi", ".sh", ".bash"}:
                code_paths.append(name)
            elif path.name.lower().startswith("readme") and path.suffix.lower() == ".md":
                readmes.append(name)
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
            errors.append({"path": name, "error": str(error)})

    if changed_notebooks:
        for name in related_readmes:
            try:
                if not scoped_path(root, name).is_file():
                    raise ValueError("Related README is unavailable")
                readmes.append(name)
            except (OSError, ValueError) as error:
                errors.append({"path": name, "error": str(error)})

    return {
        "base": revision,
        "code": code_paths,
        "markdown_notebooks": markdown_notebooks,
        "readmes": list(dict.fromkeys(readmes)),
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("prototype", "review"))
    parser.add_argument("root", type=Path)
    parser.add_argument("input")
    parser.add_argument("--paths", nargs="*", default=[])
    parser.add_argument("--readmes", nargs="*", default=[])
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if args.operation == "prototype":
            result = prototypes(root, scoped_path(root, args.input))
        else:
            result = review(root, args.input, args.paths, args.readmes)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
