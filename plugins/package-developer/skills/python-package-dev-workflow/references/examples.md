# Python Package Examples

## Example: Create A Python Package

User:
> Turn this Python module into a reusable package with tests and a pyproject.toml.

Expected behavior:

- Trigger `python-package-dev-workflow`.
- Read `workflow.md`, `python-package.md`, and `quality-gates.md`.
- Preserve coherent existing tooling; otherwise create `src` layout and `pyproject.toml`.
- Add pytest tests and build/lint commands.
- Report any skipped checks.

## Example: Improve Existing Python Package

User:
> Audit this package before I publish it to PyPI.

Expected behavior:

- Trigger `python-package-dev-workflow`.
- Inspect package metadata, layout, tests, docs, CI, and build config.
- Run safe validation commands when feasible.
- Lead review output with release-blocking findings.

## Example: Boundary Case

User:
> Improve this Python script.

Expected behavior:

- Do not trigger solely because the file is Python.
- Trigger only if the user asks to make it a package, reusable library, installable project, documented API, built wheel/sdist, or PyPI-ready release.
