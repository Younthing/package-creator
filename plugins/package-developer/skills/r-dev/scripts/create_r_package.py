#!/usr/bin/env python3
"""Create an R package by invoking Rscript and usethis."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def r_string(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_r_script(args: argparse.Namespace) -> str:
    path = r_string(str(Path(args.path).expanduser()))
    commands = [
        "options(usethis.allow_nested_project = TRUE)",
        f".pkg_path <- normalizePath({path}, mustWork = FALSE)",
        "usethis::create_package(.pkg_path, rstudio = FALSE, open = FALSE)",
        "usethis::proj_set(.pkg_path, force = TRUE)",
        ".pkg_root <- normalizePath(.pkg_path, mustWork = TRUE)",
    ]
    if args.git != "never":
        commands.append("gert::git_init(.pkg_root)")

    commands.extend(
        [
            f"usethis::use_mit_license({r_string(args.license_holder)})",
            "usethis::use_readme_rmd()",
            ".partial_git <- file.path(.pkg_root, '.git')",
            "if (dir.exists(.partial_git) && !file.exists(file.path(.partial_git, 'config'))) unlink(.partial_git, recursive = TRUE, force = TRUE)",
            "usethis::use_roxygen_md()",
            "usethis::use_news_md()",
            "usethis::use_testthat()",
        ]
    )
    for vignette in args.vignette:
        commands.append(f"usethis::use_vignette({r_string(vignette)})")
    if args.pkgdown:
        commands.append("usethis::use_pkgdown()")
    if args.github_actions:
        commands.extend(
            [
                'usethis::use_github_action("check-standard")',
                'usethis::use_github_action("test-coverage")',
            ]
        )
    if args.pkgdown_pages:
        commands.append("usethis::use_pkgdown_github_pages()")
    return "\n".join(commands) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="Target package path passed to usethis::create_package()")
    parser.add_argument("--license-holder", default="Liu Yan", help="Name for MIT license holder")
    parser.add_argument(
        "--git",
        choices=["always", "never"],
        default="always",
        help="Git handling: initialize a standalone package repository or skip Git initialization",
    )
    parser.add_argument(
        "--vignette",
        action="append",
        default=[],
        help="Main workflow vignette name; repeat for multiple vignettes",
    )
    parser.add_argument("--no-pkgdown", dest="pkgdown", action="store_false")
    parser.add_argument("--github-actions", action="store_true", help="Add check and coverage workflows")
    parser.add_argument("--pkgdown-pages", action="store_true", help="Add pkgdown GitHub Pages workflow")
    parser.set_defaults(pkgdown=True)
    args = parser.parse_args()

    if not args.vignette:
        parser.error("at least one --vignette <main-workflow> is required")

    rscript = shutil.which("Rscript")
    if rscript is None:
        raise SystemExit("Rscript is required to create an R package with usethis.")

    subprocess.run([rscript, "-e", build_r_script(args)], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
