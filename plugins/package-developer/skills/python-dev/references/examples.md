# Python Package Examples

## Example: Create A Python Package

User:
> Turn this Python module into a reusable package with tests and a pyproject.toml.

Expected behavior:

- Trigger `python-dev`.
- Read `workflow.md`, `uv-workflow.md`, `python-package.md`, and `quality-gates.md`.
- Preserve coherent existing tooling; otherwise create a uv-first `src` layout with `pyproject.toml` and `uv.lock`.
- Add pytest tests and uv/Ruff build/lint commands.
- Report any skipped checks.

## Example: Improve Existing Python Package

User:
> Audit this package before I publish it to PyPI.

Expected behavior:

- Trigger `python-dev`.
- Inspect package metadata, layout, tests, docs, CI, uv lock/build config, and publishing workflow.
- Run safe validation commands when feasible.
- Lead review output with release-blocking findings.

## Example: uv Release Prep

User:
> Prepare this package for PyPI with uv.

Expected behavior:

- Trigger `python-dev`.
- Prefer `uv sync --locked --all-extras --dev`, `uv run` checks, `uv build --no-sources`, and isolated wheel/sdist smoke tests.
- Prefer Trusted Publishing and `uv publish` for CI release workflows.
- Do not request a PyPI token unless the user explicitly requires token-based publishing.

## Example: Boundary Case

User:
> Improve this Python script.

Expected behavior:

- Do not trigger solely because the file is Python.
- Trigger only if the user asks to make it a package, reusable library, installable project, documented API, built wheel/sdist, or PyPI-ready release.
