# Python Package Development Workflow

Use this workflow for Python package create, refactor, repair, review, and release-prep tasks.

## 1. Establish The Contract

Extract or infer these items before implementation:

- Distribution name, import package name, target users, supported Python versions, license, and distribution target.
- Public API: functions, classes, CLI entry points, inputs, outputs, errors, side effects, and compatibility expectations.
- Toolchain target: uv-first default, migration to uv, or preservation of an existing coherent toolchain.
- Reference standards: user-provided docs, examples, existing project conventions, PyPI constraints, PyPA guidance, uv guidance, or team rules.
- Non-goals: features or platforms explicitly out of scope.

Ask only when a missing answer materially changes package layout, public API, license, dependency strategy, uv migration, or release target. Otherwise state the assumption and proceed.

## 2. Inspect Existing Work

Run `rg --files` from the repository root. For existing Python packages, also run:

```bash
python3 <skill-dir>/scripts/inspect_python_package.py <repo-root>
```

Then inspect relevant files directly:

- `pyproject.toml`
- `src/` or top-level import package directories
- `tests/`
- `README.md`
- `LICENSE`
- `.github/workflows/`
- `uv.lock`, `.python-version`, and existing Ruff, pytest, mypy, pyright, tox, nox, uv, hatch, poetry, or pdm config

Do not infer quality from file presence alone. Read representative code, tests, and metadata before changing design.

## 3. Map Requirements To Deliverables

Create a working trace map, even if it stays internal:

- Each required behavior has implementation.
- Each public behavior has pytest coverage.
- Each public API has user-facing documentation or README coverage.
- Each dependency is justified as runtime, optional user-facing feature, dev, test, docs, or security tooling.
- Each reference-standard rule is satisfied, explicitly deferred, or not applicable.

When references conflict, prefer this order:

1. Explicit user instruction in the current task.
2. Repository-local standards and existing coherent tooling.
3. Official uv and Python packaging standards.
4. This skill's uv-first default conventions.

## 4. Design Before Editing

Choose the smallest public API that satisfies the requirements. Define:

- Stable module, function, class, and CLI names.
- Input validation boundaries.
- Return types and exception behavior.
- File/network side effects.
- Serialization and data model boundaries.
- Backward-compatibility constraints for existing packages.

Avoid broad rewrites when local changes solve the package-quality problem.

## 5. Implement As A Python Package

For new packages, create the full minimal package surface in one pass: `pyproject.toml`, `uv.lock`, source package, tests, README, license file or selected license, and development tooling config. Use `references/uv-workflow.md` for the default command sequence.

For existing packages, preserve coherent conventions. Migrate to uv only when requested, when the repository already partially uses uv, or when replacing an incoherent toolchain improves correctness, packageability, testing, metadata, documentation, or user-facing API quality.

Do not commit generated build artifacts under `dist/`, caches, virtualenvs, or coverage outputs unless the repository already tracks them intentionally.

## 6. Validate And Report

Before final output, read `quality-gates.md`, run the applicable checks, and fix failures that are in scope. If a tool is missing, report the missing command and the exact check that remains unverified.

Final output should include changed files, validation commands run, commands not run with reasons, assumptions, and residual risks.
