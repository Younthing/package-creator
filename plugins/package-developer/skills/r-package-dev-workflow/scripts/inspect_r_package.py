#!/usr/bin/env python3
"""Inspect R package structure and print a compact JSON summary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def exists(root: Path, relative: str) -> bool:
    return (root / relative).exists()


def read_description(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}

    fields: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not raw_line.strip():
            continue
        if raw_line[0].isspace() and current_key:
            fields[current_key] += " " + raw_line.strip()
            continue
        if ":" in raw_line:
            key, value = raw_line.split(":", 1)
            current_key = key.strip()
            fields[current_key] = value.strip()
    return fields


def detect(root: Path) -> dict[str, object]:
    description = read_description(root / "DESCRIPTION")
    workflow_dir = root / ".github" / "workflows"
    workflow_files = sorted(
        path.name for path in workflow_dir.glob("*.yaml")
    ) + sorted(path.name for path in workflow_dir.glob("*.yml"))
    vignette_files = sorted(path.name for path in (root / "vignettes").glob("*.Rmd"))
    markers = {
        "DESCRIPTION": exists(root, "DESCRIPTION"),
        "R/": exists(root, "R"),
        "NAMESPACE": exists(root, "NAMESPACE"),
        "tests/testthat/": exists(root, "tests/testthat"),
        "man/": exists(root, "man"),
        "vignettes/": exists(root, "vignettes"),
        "data/": exists(root, "data"),
        "inst/": exists(root, "inst"),
        "README.Rmd": exists(root, "README.Rmd"),
        "README.md": exists(root, "README.md"),
        "NEWS.md": exists(root, "NEWS.md"),
        "_pkgdown.yml": exists(root, "_pkgdown.yml"),
        ".github/workflows/": exists(root, ".github/workflows"),
    }
    is_package = markers["DESCRIPTION"] or markers["R/"]

    return {
        "root": str(root),
        "exists": root.exists(),
        "detected_language": "r" if is_package else None,
        "package": description.get("Package"),
        "version": description.get("Version"),
        "license": description.get("License"),
        "title": description.get("Title"),
        "authors_at_r": description.get("Authors@R"),
        "description": description.get("Description"),
        "imports": description.get("Imports"),
        "roxygen_note": description.get("RoxygenNote"),
        "suggests": description.get("Suggests"),
        "testthat_edition": description.get("Config/testthat/edition"),
        "markers": markers,
        "vignettes": vignette_files,
        "github_workflows": workflow_files,
        "suggested_validation_commands": [
            "Rscript -e 'devtools::load_all()'",
            "Rscript -e 'devtools::document()'",
            "Rscript -e 'devtools::test()'",
            "Rscript -e 'devtools::check()'",
            "Rscript -e 'devtools::check(args = c(\"--as-cran\"))'",
            "Rscript -e 'urlchecker::url_check()'",
            "Rscript -e 'spelling::spell_check_package()'",
            "Rscript -e 'pkgdown::build_site()'",
        ]
        if is_package
        else [],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="R package or repository root")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    print(json.dumps(detect(root), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
