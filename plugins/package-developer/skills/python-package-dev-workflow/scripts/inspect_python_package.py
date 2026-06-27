#!/usr/bin/env python3
"""Inspect Python package structure and print a compact JSON summary."""

from __future__ import annotations

import argparse
import configparser
import json
from pathlib import Path
from typing import Any

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python < 3.11 fallback
    tomllib = None  # type: ignore[assignment]


def exists(root: Path, relative: str) -> bool:
    return (root / relative).exists()


def read_pyproject(path: Path) -> dict[str, Any]:
    if not path.exists() or tomllib is None:
        return {}
    with path.open("rb") as file:
        try:
            return tomllib.load(file)
        except Exception as exc:  # noqa: BLE001 - report parse issue in JSON
            return {"_parse_error": str(exc)}


def read_setup_cfg(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    parser = configparser.ConfigParser()
    parser.read(path)
    if not parser.has_section("metadata"):
        return {}
    return dict(parser.items("metadata"))


def find_python_packages(root: Path) -> list[str]:
    packages: list[str] = []
    search_roots = [root / "src", root]
    ignored = {".git", ".venv", "venv", "env", "tests", "docs", "build", "dist"}

    for base in search_roots:
        if not base.exists():
            continue
        for init_file in base.rglob("__init__.py"):
            if any(part in ignored for part in init_file.parts):
                continue
            package_dir = init_file.parent
            try:
                rel = package_dir.relative_to(base)
            except ValueError:
                continue
            if rel.parts:
                packages.append(".".join(rel.parts))

    return sorted(set(packages))


def detect(root: Path) -> dict[str, Any]:
    pyproject = read_pyproject(root / "pyproject.toml")
    setup_cfg = read_setup_cfg(root / "setup.cfg")

    markers = {
        "pyproject.toml": exists(root, "pyproject.toml"),
        "setup.cfg": exists(root, "setup.cfg"),
        "setup.py": exists(root, "setup.py"),
        "src/": exists(root, "src"),
        "tests/": exists(root, "tests"),
        "README.md": exists(root, "README.md"),
        "LICENSE": exists(root, "LICENSE"),
        ".github/workflows/": exists(root, ".github/workflows"),
    }
    packages = find_python_packages(root)
    is_package = markers["pyproject.toml"] or markers["setup.cfg"] or markers["setup.py"] or bool(packages)

    pyproject_project = pyproject.get("project", {}) if isinstance(pyproject, dict) else {}
    pyproject_tool = pyproject.get("tool", {}) if isinstance(pyproject, dict) else {}

    return {
        "root": str(root),
        "exists": root.exists(),
        "detected_language": "python" if is_package else None,
        "project_name": pyproject_project.get("name") or setup_cfg.get("name"),
        "version": pyproject_project.get("version"),
        "dynamic": pyproject_project.get("dynamic"),
        "build_backend": pyproject.get("build-system", {}).get("build-backend")
        if isinstance(pyproject, dict)
        else None,
        "packages": packages,
        "markers": markers,
        "has_ruff_config": "ruff" in pyproject_tool,
        "has_pytest_config": "pytest" in pyproject_tool,
        "has_mypy_config": "mypy" in pyproject_tool,
        "has_pyright_config": "pyright" in pyproject_tool,
        "suggested_validation_commands": [
            'python -m pip install -e ".[dev]"',
            "python -m pytest",
            "python -m ruff check .",
            "python -m ruff format --check .",
            "python -m build",
            "python -m twine check dist/*",
        ]
        if is_package
        else [],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="Python package or repository root")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    print(json.dumps(detect(root), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
