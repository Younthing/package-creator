---
name: python-package-dev-workflow
description: Develop, refactor, harden, or review production-quality Python packages from user requirements and reference standards. Use when the user asks to create a Python package, improve a Python package, convert modules or scripts into an installable package, design Python package APIs, configure pyproject.toml, choose packaging backends, add pytest tests, add Ruff formatting/linting, build wheels/sdists, prepare PyPI publishing, or assess Python package release readiness.
---

# Python Package Dev Workflow

## Purpose

Build Python packages as reusable products: clean `pyproject.toml`, coherent package layout, small public API, pytest coverage, lint/build checks, useful README examples, and explicit PyPI-style quality gates.

## Workflow

1. Determine whether the task is create, refactor, review, release-prep, or repair.
2. Inspect the repository before deciding: run `rg --files` and, for existing code, `python3 scripts/inspect_python_package.py <repo-root>`.
3. Read `references/workflow.md` for the Python package process.
4. Read `references/python-package.md` for Python-specific structure, metadata, tests, docs, and checks.
5. Read `references/quality-gates.md` before finalizing implementation or review findings.
6. Read `references/examples.md` only when trigger behavior or output shape is unclear.

## Core Rules

- Treat user requirements and user-provided Python package standards as the source of truth. If they conflict with this skill, surface the conflict and follow the user's stated standard unless it would break the package.
- Prefer `pyproject.toml` and `src` layout for new libraries unless existing repository standards or user requirements justify another choice.
- Keep the public API small, typed where practical, and stable in return types and exceptions.
- Avoid import-time side effects, implicit network calls, environment mutation, uncontrolled file writes, and logging configuration.
- Add or update pytest tests with behavior changes. Do not claim PyPI readiness if install, build, metadata, tests, or lint checks were skipped.
- End with changed files, validation commands run, commands not run with reasons, and remaining risks.

## Supporting Files

- `references/workflow.md`: Main Python package operating procedure and decision rules.
- `references/python-package.md`: Python package structure, pyproject metadata, tests, docs, and checks.
- `references/quality-gates.md`: Python-specific completion criteria and validation commands.
- `references/examples.md`: Representative Python package trigger and output behavior.
- `scripts/inspect_python_package.py`: Read-only Python package structure detector.
