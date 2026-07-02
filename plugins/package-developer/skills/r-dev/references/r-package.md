# R Package Standards

Use this file for R package creation, refactoring, review, and release-prep.

Primary references:

- R Packages (2e): https://r-pkgs.org/
- tidyverse style guide: https://style.tidyverse.org/
- usethis: https://usethis.r-lib.org/
- roxygen2: https://roxygen2.r-lib.org/
- testthat: https://testthat.r-lib.org/

## Default Structure

Prefer the standard package shape:

```text
pkg/
  R/
  tests/testthat/
  man/
  vignettes/
  data/
  inst/
  DESCRIPTION
  NAMESPACE
  README.Rmd
  NEWS.md
```

Use `usethis` helpers when available and appropriate. If the repository already has a valid package structure, edit directly rather than recreating it. For new packages, invoke usethis from R or through `scripts/create_r_package.py`; do not manually create the package skeleton with Python directory/file generation.

## Lifecycle Workflow

### Create Package Once

Use `rstudio = FALSE` for agent and CLI execution:

```r
usethis::create_package("pkg", rstudio = FALSE, open = FALSE)
usethis::proj_set("pkg", force = TRUE)
gert::git_init("pkg")
usethis::use_mit_license("Name")
usethis::use_readme_rmd()
usethis::use_roxygen_md()
usethis::use_news_md()
usethis::use_testthat()
usethis::use_vignette("<main-workflow>")
usethis::use_pkgdown()
```

If `pkg` is inside an existing repository or project, run `options(usethis.allow_nested_project = TRUE)` before `create_package()`. `cd`/`setwd()` is not enough: `usethis` can still resolve the active project to the parent repository. Always call `usethis::proj_set("<target-path>", force = TRUE)` before `use_mit_license()`, `use_readme_rmd()`, `use_testthat()`, or other follow-up helpers.

Initialize Git inside the package by default, even when it is nested under a parent repository, when the package is intended to be a standalone repository. For monorepo-style package directories, skip `gert::git_init()` or pass `--git never` to the wrapper, and remove any partial `.git/hooks/` directory that `use_readme_rmd()` leaves behind.

Choose the vignette name from the main user workflow, such as `analysis-workflow`, `gene-list`, or `variant-annotation`; do not force `introduction` unless that is the clearest name.

For GitHub-hosted packages, add CI/CD:

```r
usethis::use_github_action("check-standard")
usethis::use_github_action("test-coverage")
usethis::use_pkgdown_github_pages()
```

### Add A Function

Create implementation and tests together so coverage evolves with the API:

```r
usethis::use_r("name")
usethis::use_test("name")

devtools::load_all()
devtools::test()
```

### Before Commit

```r
styler::style_pkg()
lintr::lint_package()
devtools::document()
devtools::test()
devtools::check()
```

### Before Release

```r
devtools::check(args = c("--as-cran"))
urlchecker::url_check()
spelling::spell_check_package()
pkgdown::build_site()
```

## API Design

- Use `snake_case` for functions and variables.
- Use similar function names, argument names, and return values for similar tasks.
- Keep exported functions few, cohesive, and documented.
- Put data arguments first for data-frame workflows.
- Keep data-frame functions pipe-friendly by making the first argument naturally accept `%>%` or `|>`.
- Use tidy evaluation only when it materially improves user ergonomics; document it clearly.
- Return stable types.
- Do not read global variables, change working directory, attach packages, or write files silently.
- Follow the low-surprise principle: function names, argument names, and documented behavior must match what the function actually does.
- Prefer explicit namespace calls such as `dplyr::mutate()` unless imports are deliberately managed.

## DESCRIPTION

Keep metadata complete and dependencies narrow:

- `Imports`: runtime dependencies required by package code.
- `Suggests`: tests, vignettes, examples, optional integrations, and development helpers.
- Avoid `Depends` unless attaching another package is truly required for users.
- Do not import all of `tidyverse` unless the package genuinely needs it at runtime.
- Keep `Config/testthat/edition: 3` for modern testthat suites.
- Ensure `Encoding: UTF-8` and `Roxygen: list(markdown = TRUE)` when using roxygen markdown.
- Include `Title`, `Authors@R`, `Description`, `License`, and `RoxygenNote` when generating or repairing package metadata.

## Documentation

Use roxygen comments next to exported functions:

- Use the standard roxygen tag order below for exported functions:

```r
#' @title Function title or user-facing name.
#' @description Short description of what the function does.
#' @param arg_name Type, length or shape when relevant, and detailed meaning.
#' @return Return value type and important invariants.
#' @usage function_name(arg_name)
#' @examples
#' function_name(example_value)
#' @details Further explanation of the function mechanism and edge cases.
#' @keywords keyword1 keyword2
#' @import package_name
#' @export
```

- `@title` explains the user-facing operation.
- `@description` explains why and when to use it.
- Every `@param` has type, length or shape when relevant, and meaning.
- `@return` states the exact return type and important invariants.
- `@usage` shows the canonical function call.
- `@examples` should run quickly and not depend on unavailable external state.
- `@details` explains non-obvious mechanisms, assumptions, edge cases, and side effects.
- `@keywords` should be meaningful for documentation indexing.
- `@import` declares external package dependencies only when an import is intentional. Prefer precise imports or `pkg::fun()` when broad package import would be unnecessary.
- `@export` appears only on functions intended for the public API.
- Complex workflows belong in vignettes, not oversized help pages.
- Every package should include at least one vignette for the main usage workflow unless the package is deliberately tiny/internal and the reason is stated.

After roxygen edits, run:

```r
devtools::document()
```

## Tests

Use `testthat` for all public behavior. Cover:

- Normal inputs.
- Empty, missing, `NA`, `NULL`, length mismatch, zero, and boundary inputs where relevant.
- Wrong type and invalid argument errors.
- Return type stability.
- User mistakes likely for the API.
- Snapshot tests only for stable user-facing text or structured output.

Run:

```r
devtools::test()
```

## Errors

Write user-actionable errors. Prefer `cli::cli_abort()` when `cli` is already a dependency or justified:

- Name the bad argument.
- Say what was expected.
- Include the problematic condition.
- Say how to fix it when the fix is not obvious.

Do not use vague errors like `stop("bad input")`.

## Validation

For implementation tasks, run the strongest available subset:

```r
devtools::load_all()
styler::style_pkg()
lintr::lint_package()
devtools::document()
devtools::test()
devtools::check()
```

For CRAN readiness, also run or inspect `devtools::check(args = c("--as-cran"))`, `urlchecker::url_check()`, `spelling::spell_check_package()`, `pkgdown::build_site()`, `cran-comments.md`, reverse dependency impact when applicable, examples, vignettes, URLs, spelling, and `R CMD check` notes/warnings/errors.
