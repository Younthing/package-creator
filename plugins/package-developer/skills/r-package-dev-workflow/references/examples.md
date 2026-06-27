# R Package Examples

## Example: Create An R Package

User:
> Create an R package for sales growth metrics from these requirements and use tidyverse style.

Expected behavior:

- Trigger `r-package-dev-workflow`.
- Read `workflow.md`, `r-package.md`, and `quality-gates.md`.
- Create package structure, `DESCRIPTION`, R functions, roxygen docs, tests, README, and NEWS.
- Run available R validation commands.
- Report any skipped checks.

## Example: Improve Existing R Package

User:
> Improve this R package before CRAN submission.

Expected behavior:

- Trigger `r-package-dev-workflow`.
- Inspect `DESCRIPTION`, `NAMESPACE`, `R/`, tests, docs, vignettes, README, and CI.
- Run safe validation commands when feasible.
- Lead review output with release-blocking findings.

## Example: Boundary Case

User:
> Improve this R analysis script.

Expected behavior:

- Do not trigger solely because the file is R.
- Trigger only if the user asks to make it a package, reusable library, documented API, checked release artifact, or CRAN-ready project.
