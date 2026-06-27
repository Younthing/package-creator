# R Package Quality Gates

Use these gates before finalizing an R package implementation, repair, or review.

## Definition Of Done

An R package is not done until these are true or explicitly deferred:

- Requirements traceability: each required behavior maps to code, tests, and documentation.
- Public API: exported function names, arguments, return types, errors, and side effects are intentional and documented.
- Package metadata: `DESCRIPTION` name, version, title, description, license, authors, dependencies, and URLs are coherent.
- Dependency discipline: runtime dependencies are minimal; tests, docs, examples, and optional integrations are in `Suggests`.
- Package structure: `R/`, `tests/testthat/`, generated `man/`/`NAMESPACE`, `README.Rmd`, `NEWS.md`, at least one main-workflow vignette, and pkgdown config exist when appropriate; `data/` and `inst/` are used only for their intended package roles.
- Tests: meaningful testthat tests exist for normal, boundary, and invalid inputs.
- Documentation: README gives installation and a minimal working example; exported functions have standardized roxygen docs with `@title`, `@description`, `@param`, `@return`, `@usage`, `@examples`, `@details`, `@keywords`, dependency import tags when needed, and `@export`.
- Installation/check: package can be loaded and checked in an isolated environment.
- CI/CD: a GitHub-hosted reusable package has `check-standard`, `test-coverage`, and pkgdown GitHub Pages automation or a clear reason it does not.
- No hidden state: load and function calls do not perform uncontrolled IO, network calls, package attachment, environment mutation, or working-directory changes.

## Preferred Commands

Function development:

```r
usethis::use_r("name")
usethis::use_test("name")
devtools::load_all()
devtools::test()
```

Before commit:

```r
styler::style_pkg()
lintr::lint_package()
devtools::document()
devtools::test()
devtools::check()
```

Before release:

```r
devtools::check(args = c("--as-cran"))
urlchecker::url_check()
spelling::spell_check_package()
pkgdown::build_site()
```

## Release-Quality Threshold

- `devtools::check()` has 0 errors, 0 warnings, and justified notes only.
- `devtools::check(args = c("--as-cran"))` has 0 errors, 0 warnings, and justified notes only before release.
- `NAMESPACE` and `man/` are regenerated after roxygen changes.
- `DESCRIPTION` dependencies match actual namespace usage.
- Examples and vignettes run or are explicitly marked for justified constraints.
- pkgdown site builds before publishing documentation.

## Review Output Severity

For R package reviews, order findings by release risk:

- Critical: package cannot install, load, check, or satisfy core requirements.
- High: public API is wrong, tests are missing for core behavior, dependency metadata is incorrect, or CRAN checks would fail.
- Medium: documentation gaps, weak edge-case handling, avoidable side effects, brittle tests, or maintainability problems.
- Low: style, naming, small ergonomics, or cleanup that does not block package use.

## When Checks Cannot Run

If a command is unavailable, too slow, network-dependent, or unsafe:

- State the exact command not run.
- State the reason.
- State what confidence remains and what risk is unverified.
- Do not label the package CRAN-ready or release-ready.
