# Python Package Quality Gates

Use these gates before finalizing a Python package implementation, repair, or review.

## Definition Of Done

A Python package is not done until these are true or explicitly deferred:

- Requirements traceability: each required behavior maps to code, tests, and documentation.
- Public API: names, arguments, return types, exceptions, and side effects are intentional and documented.
- Package metadata: `pyproject.toml` name, version, description, readme, license, license files, authors, dependencies, dependency groups, optional dependencies, import names when useful, and URLs are coherent.
- Dependency discipline: runtime dependencies are minimal; user-facing optional features are separated from dev, test, docs, and security dependency groups.
- Tests: meaningful pytest tests exist for normal, boundary, and invalid inputs.
- Documentation: README gives installation and a minimal working example; public APIs are documented where needed.
- Installation/build: package can be installed in an isolated environment and build artifacts validate.
- CI: a reusable package has test/check automation or a clear reason it does not.
- No hidden state: imports do not perform uncontrolled IO, network calls, logging configuration, environment mutation, or file writes.
- Release security: PyPI publishing uses Trusted Publishing when feasible and does not require storing long-lived PyPI tokens in repository files.

## Preferred uv Commands

```bash
uv lock --check
uv sync --locked --all-extras --dev
uv run ruff format --check
uv run ruff check
uv run pytest
uv build
```

Run static typing when configured:

```bash
uv run mypy
# or
uv run pyright
```

Run security checks when configured or appropriate:

```bash
uv run bandit -r src
uv run pip-audit
```

## Release-Quality Threshold

- Tests pass from an installed package, not only from source-path imports.
- Lint and format checks pass or deviations are documented repository standards.
- `uv lock --check` passes and CI uses `uv sync --locked`.
- Build creates source distribution and wheel when appropriate, preferably with `uv build --no-sources`.
- Wheel and sdist pass isolated smoke tests such as `uv run --isolated --no-project --with dist/*.whl tests/smoke_test.py`.
- Type checks pass when the project has type-checking configured.
- Publish workflow prefers tag-triggered `uv publish` with PyPI Trusted Publishing.

## Review Output Severity

For Python package reviews, order findings by release risk:

- Critical: package cannot sync, install, import, build, or satisfy core requirements.
- High: public API is wrong, tests are missing for core behavior, dependency metadata is incorrect, lock/build workflow is broken, or release artifacts would be broken.
- Medium: documentation gaps, weak edge-case handling, avoidable side effects, brittle tests, or maintainability problems.
- Low: style, naming, small ergonomics, or cleanup that does not block package use.

## When Checks Cannot Run

If a command is unavailable, too slow, network-dependent, or unsafe:

- State the exact command not run.
- State the reason.
- State what confidence remains and what risk is unverified.
- Do not label the package PyPI-ready or release-ready.
