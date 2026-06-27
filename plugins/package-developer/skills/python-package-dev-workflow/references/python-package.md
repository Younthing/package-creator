# Python Package Standards

Use this file for Python package creation, refactoring, review, and release-prep.

Primary references:

- Python Packaging User Guide: https://packaging.python.org/
- Writing `pyproject.toml`: https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- `src` layout discussion: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- pytest docs: https://docs.pytest.org/
- Ruff docs: https://docs.astral.sh/ruff/

## Default Structure

For new libraries, prefer `src` layout:

```text
pkg/
  pyproject.toml
  README.md
  LICENSE
  src/package_name/
    __init__.py
  tests/
```

Use flat layout only when the existing repository already uses it coherently, the package is tiny and internal, or the user explicitly requests it.

## `pyproject.toml`

Use `pyproject.toml` as the packaging and tool configuration center.

Required baseline:

- `[build-system]` with `requires` and `build-backend`.
- `[project]` metadata for package name, version or dynamic version, description, readme, Python requirement, license, authors or maintainers when known, classifiers when useful, dependencies, optional dependencies, and URLs.
- `[tool.*]` sections for project-local tool config.

Backend choice:

- Preserve the existing backend if it is coherent.
- Use Hatchling, Setuptools, Flit, PDM backend, or uv-build for pure Python according to the repository's tooling and user preference.
- Use Setuptools, scikit-build-core, meson-python, or maturin only when compiled extensions or native build needs justify them.
- Avoid `setup.py` for new projects unless programmatic build configuration is required.

Dependency rules:

- Runtime dependencies go in `project.dependencies`.
- Optional features go in `project.optional-dependencies`.
- Dev, test, and doc tools should be optional groups such as `dev`, `test`, or `docs`, unless the project uses a lockfile or tool-specific dependency system.
- Version bounds should be justified by compatibility, security, or API constraints.

## Code And API

- Keep import package names valid Python identifiers; distribution names may use hyphens.
- Write explicit public exports in `__init__.py` only when they form a stable API.
- Prefer typed function signatures for public code.
- Validate inputs at package boundaries and raise specific exceptions with actionable messages.
- Avoid import-time side effects, implicit network calls, file writes, logging configuration, or environment mutation.
- Keep CLI entry points thin; delegate behavior to testable library functions.

## Tests

Use `pytest` unless the repository already standardizes on another runner.

Cover:

- Normal behavior.
- Edge cases and invalid inputs.
- Public error messages.
- CLI behavior with subprocess or runner helpers when applicable.
- Import smoke test from an installed package, especially for `src` layout.

Prefer tests that assert behavior over implementation details.

## Linting, Formatting, And Types

Prefer Ruff for linting and formatting on new packages unless repository standards differ:

```bash
python -m ruff check .
python -m ruff format --check .
```

Run static typing when configured:

```bash
python -m mypy src tests
# or
python -m pyright
```

Do not introduce a type checker config that creates broad unrelated failures unless type quality is part of the request.

## Build And Release Checks

Run the strongest available subset:

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m build
python -m twine check dist/*
```

If `build` or `twine` are not installed, report that package artifact validation was not run. Do not call the package PyPI-ready unless build and metadata checks pass.
