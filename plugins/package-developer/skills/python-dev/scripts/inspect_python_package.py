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


def ignored_path(path: Path) -> bool:
    ignored = {
        ".git",
        ".mypy_cache",
        ".pytest_cache",
        ".ruff_cache",
        ".venv",
        "__pycache__",
        "build",
        "dist",
        "docs",
        "env",
        "htmlcov",
        "scripts",
        "tests",
        "venv",
    }
    return any(part in ignored for part in path.parts)


def package_search_roots(root: Path) -> list[Path]:
    src = root / "src"
    return [src] if src.exists() else [root]


def find_python_packages(root: Path) -> list[str]:
    packages: list[str] = []

    for base in package_search_roots(root):
        if not base.exists():
            continue
        for init_file in base.rglob("__init__.py"):
            if ignored_path(init_file):
                continue
            package_dir = init_file.parent
            try:
                rel = package_dir.relative_to(base)
            except ValueError:
                continue
            if rel.parts:
                packages.append(".".join(rel.parts))

    return sorted(set(packages))


def find_namespace_package_dirs(root: Path) -> list[str]:
    namespace_dirs: list[str] = []

    for base in package_search_roots(root):
        if not base.exists():
            continue
        for py_file in base.rglob("*.py"):
            if ignored_path(py_file) or py_file.name == "__init__.py":
                continue
            package_dir = py_file.parent
            if (package_dir / "__init__.py").exists():
                continue
            try:
                rel = package_dir.relative_to(base)
            except ValueError:
                continue
            if rel.parts:
                namespace_dirs.append(".".join(rel.parts))

    return sorted(set(namespace_dirs))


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
        "uv.lock": exists(root, "uv.lock"),
        ".python-version": exists(root, ".python-version"),
        ".github/workflows/": exists(root, ".github/workflows"),
    }
    packages = find_python_packages(root)
    namespace_package_dirs = find_namespace_package_dirs(root)
    is_package = markers["pyproject.toml"] or markers["setup.cfg"] or markers["setup.py"] or bool(packages)

    pyproject_project = pyproject.get("project", {}) if isinstance(pyproject, dict) else {}
    pyproject_tool = pyproject.get("tool", {}) if isinstance(pyproject, dict) else {}
    dependency_groups = pyproject.get("dependency-groups", {}) if isinstance(pyproject, dict) else {}
    optional_dependencies = (
        pyproject_project.get("optional-dependencies", {}) if isinstance(pyproject_project, dict) else {}
    )

    return {
        "root": str(root),
        "exists": root.exists(),
        "detected_language": "python" if is_package else None,
        "project_name": pyproject_project.get("name") or setup_cfg.get("name"),
        "version": pyproject_project.get("version"),
        "dynamic": pyproject_project.get("dynamic"),
        "requires_python": pyproject_project.get("requires-python"),
        "dependency_groups": sorted(dependency_groups) if isinstance(dependency_groups, dict) else [],
        "optional_dependencies": sorted(optional_dependencies)
        if isinstance(optional_dependencies, dict)
        else [],
        "build_backend": pyproject.get("build-system", {}).get("build-backend")
        if isinstance(pyproject, dict)
        else None,
        "packages": packages,
        "namespace_package_dirs": namespace_package_dirs,
        "markers": markers,
        "has_dependency_groups": isinstance(dependency_groups, dict) and bool(dependency_groups),
        "has_uv_config": markers["uv.lock"] or "uv" in pyproject_tool,
        "has_ruff_config": "ruff" in pyproject_tool,
        "has_pytest_config": "pytest" in pyproject_tool,
        "has_mypy_config": "mypy" in pyproject_tool,
        "has_pyright_config": "pyright" in pyproject_tool,
        "suggested_validation_commands": [
            "uv lock --check",
            "uv sync --locked --all-extras --dev",
            "uv run ruff format --check",
            "uv run ruff check",
            "uv run pytest",
            "uv build",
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
