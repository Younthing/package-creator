---
name: r-package-dev-workflow
description: Develop, refactor, harden, or review production-quality R packages from user requirements and reference standards. Use when the user asks to create an R package, improve an R package, convert R scripts into a package, design R package APIs, write standardized roxygen2 function comments, configure DESCRIPTION/NAMESPACE, add testthat tests, add vignettes, configure pkgdown, add GitHub Actions for R CMD check or coverage, prepare CRAN checks including --as-cran, URL checks, spelling checks, or assess R package release readiness.
---

# R Package Dev Workflow

## Purpose

Build R packages as reusable products: a small public API, disciplined `DESCRIPTION`, roxygen documentation, testthat coverage, readable examples, and explicit CRAN-style quality gates.

## Workflow

1. Determine whether the task is create, refactor, review, release-prep, or repair.
2. Inspect the repository before deciding: run `rg --files` and, for existing code, `python3 scripts/inspect_r_package.py <repo-root>`.
3. Read `references/workflow.md` for the R package process.
4. Read `references/r-package.md` for R-specific structure, API, metadata, documentation, tests, and checks.
5. Read `references/quality-gates.md` before finalizing implementation or review findings.
6. Read `references/examples.md` only when trigger behavior or output shape is unclear.

## Core Rules

- Treat user requirements and user-provided R package standards as the source of truth. If they conflict with this skill, surface the conflict and follow the user's stated standard unless it would break the package.
- Keep exported functions few, cohesive, named consistently, and stable in return types.
- Do not hide global state: avoid implicit working-directory changes, package attachment, uncontrolled file writes, or network access unless the user explicitly requires them.
- Preserve coherent existing R package tooling. Replace tooling only when it blocks the requested quality target.
- Add or update testthat tests with behavior changes. Do not claim CRAN readiness if documentation, tests, or checks were skipped.
- End with changed files, validation commands run, commands not run with reasons, and remaining risks.

## Supporting Files

- `references/workflow.md`: Main R package operating procedure and decision rules.
- `references/r-package.md`: R package structure, metadata, tests, docs, and checks.
- `references/quality-gates.md`: R-specific completion criteria and validation commands.
- `references/examples.md`: Representative R package trigger and output behavior.
- `scripts/create_r_package.py`: Python wrapper that invokes `Rscript` and `usethis` for new R package scaffolds.
- `scripts/inspect_r_package.py`: Read-only R package structure detector.
