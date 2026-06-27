# Python Package Quality Gates

Use these gates before finalizing a Python package implementation, repair, or review.

## Definition Of Done

A Python package is not done until these are true or explicitly deferred:

- Requirements traceability: each required behavior maps to code, tests, and documentation.
- Public API: names, arguments, return types, exceptions, and side effects are intentional and documented.
- Package metadata: `pyproject.toml` name, version, description, readme, license, authors, dependencies, optional dependencies, and URLs are coherent.
- Dependency discipline: runtime dependencies are minimal; dev, test, docs, and optional feature dependencies are separated.
- Tests: meaningful pytest tests exist for normal, boundary, and invalid inputs.
- Documentation: README gives installation and a minimal working example; public APIs are documented where needed.
- Installation/build: package can be installed in an isolated environment and build artifacts validate.
- CI: a reusable package has test/check automation or a clear reason it does not.
- No hidden state: imports do not perform uncontrolled IO, network calls, logging configuration, environment mutation, or file writes.

## Preferred Commands

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m build
python -m twine check dist/*
```

Run static typing when configured:

```bash
python -m mypy src tests
# or
python -m pyright
```

## Release-Quality Threshold

- Tests pass from an installed package, not only from source-path imports.
- Lint and format checks pass or deviations are documented repository standards.
- Build creates source distribution and wheel when appropriate.
- Metadata check passes.
- Type checks pass when the project has type-checking configured.

## Review Output Severity

For Python package reviews, order findings by release risk:

- Critical: package cannot install, import, build, or satisfy core requirements.
- High: public API is wrong, tests are missing for core behavior, dependency metadata is incorrect, or release artifacts would be broken.
- Medium: documentation gaps, weak edge-case handling, avoidable side effects, brittle tests, or maintainability problems.
- Low: style, naming, small ergonomics, or cleanup that does not block package use.

## When Checks Cannot Run

If a command is unavailable, too slow, network-dependent, or unsafe:

- State the exact command not run.
- State the reason.
- State what confidence remains and what risk is unverified.
- Do not label the package PyPI-ready or release-ready.
