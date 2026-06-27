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
    commands = [
        f"usethis::create_package({r_string(str(Path(args.path).expanduser()))}, rstudio = FALSE)",
        "usethis::use_git()",
        f"usethis::use_mit_license({r_string(args.license_holder)})",
        "usethis::use_readme_rmd()",
        "usethis::use_roxygen_md()",
        "usethis::use_news_md()",
        "usethis::use_testthat()",
    ]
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
