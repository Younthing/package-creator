---
name: python-dev
description: Develop, refactor, harden, or review production-quality Python packages with a uv-first workflow. Use when the user asks to create a Python package, improve a Python package, convert modules or scripts into an installable package, design Python package APIs, configure pyproject.toml, use uv init/add/sync/run/lock/build/publish, manage dependency groups, add pytest tests, add Ruff formatting/linting, build wheels/sdists, prepare PyPI publishing with Trusted Publishing, or assess Python package release readiness.
---

# Python Dev

## Purpose

Build Python packages as reusable products with a uv-first toolchain: clean `pyproject.toml`, `src` layout, small public API, pytest coverage, Ruff checks, locked dependency workflow, wheel/sdist smoke tests, useful README examples, and explicit PyPI-style quality gates.

## Workflow

1. Determine whether the task is create, refactor, review, release-prep, or repair.
2. Inspect the repository before deciding: run `rg --files` and, for existing code, `python3 <skill-dir>/scripts/inspect_python_package.py <repo-root>`.
3. Read `references/workflow.md` for the Python package process.
4. Read `references/uv-workflow.md` for the default uv commands and release flow.
5. Read `references/python-package.md` for Python-specific structure, metadata, tests, docs, and checks.
6. Read `references/quality-gates.md` before finalizing implementation or review findings.
7. Read `references/examples.md` only when trigger behavior or output shape is unclear.

## Core Rules

- Treat user requirements and user-provided Python package standards as the source of truth. If they conflict with this skill, surface the conflict and follow the user's stated standard unless it would break the package.
- Prefer `uv`, `pyproject.toml`, `uv.lock`, dependency groups, Ruff, pytest, and `src` layout for new libraries unless existing repository standards or user requirements justify another choice.
- Keep the public API small, typed where practical, and stable in return types and exceptions.
- Avoid import-time side effects, implicit network calls, environment mutation, uncontrolled file writes, and logging configuration.
- Add or update pytest tests with behavior changes. Do not claim PyPI readiness if uv sync, lock, lint, tests, build, or installed-artifact smoke checks were skipped.
- Prefer PyPI Trusted Publishing for release workflows. Do not ask for or expose long-lived PyPI tokens unless the user explicitly requires token-based publishing.
- End with changed files, validation commands run, commands not run with reasons, and remaining risks.

## Supporting Files

- `references/workflow.md`: Main Python package operating procedure and decision rules.
- `references/uv-workflow.md`: Default uv-first local, CI, build, smoke-test, and publishing workflow.
- `references/python-package.md`: Python package structure, pyproject metadata, tests, docs, and checks.
- `references/quality-gates.md`: Python-specific completion criteria and validation commands.
- `references/examples.md`: Representative Python package trigger and output behavior.
- `scripts/inspect_python_package.py`: Read-only Python package structure detector.
