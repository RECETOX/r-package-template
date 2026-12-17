#!/usr/bin/env python3
"""Turn the RECETOX R package template into a concrete package.

Replaces the package-name tokens (packagename / Packagename / PACKAGENAME),
the {{SUMMARY}} placeholder and the default RECETOX Maintainers author in
every text file and path below this directory, then prints the manual steps
that remain. Run it inside a fresh copy of the template repository:

    python configure.py --name mypkg --summary "Turns XYZ into ABC"

Standard library only; run it before `git init` (or on a clean tree). R
package names must start with a letter and use only letters, digits and
dots (no hyphens or underscores).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

NAME_TOKENS = ("packagename", "Packagename", "PACKAGENAME")
SUMMARY_TOKEN = "{{SUMMARY}}"
DEFAULT_AUTHOR = "RECETOX Maintainers"
DEFAULT_EMAIL = "recetox@recetox.chem.ucl.ac.uk"
# R package names: start with a letter, letters/digits/dots, not ending in a dot.
VALID_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9.]*[A-Za-z0-9]$|^[A-Za-z]$")
SELF_NAME = "configure.py"

MANUAL_STEPS = """\
Next steps for '{name}':
  1. Review the result; fill the DESCRIPTION Description paragraph and
     CITATION.cff authorship, and replace the example function and vignette.
  2. Re-document and check locally in R:
     devtools::document(); devtools::check()
  3. git init -b main && git add -A && git commit -m "Initial commit from r-package-template"
     Create the repository on GitHub, then:
     git remote add origin git@github.com:RECETOX/{name}.git && git push -u origin main
  4. Delete configure.py.
  5. GitHub Pages: Settings -> Pages -> Build source "GitHub Actions"
     (the pkgdown job in .github/workflows/ci.yml deploys from main).
     Set the package URL/_pkgdown.yml url to the Pages URL.
  6. Codecov: add the repository there and store the upload token as the
     CODECOV_TOKEN repository secret (used when covr is enabled).
  7. Copy PULL_REQUEST_TEMPLATE.md, ISSUE_TEMPLATE/ and CODEOWNERS.example
     from RECETOX/github-actions docs-templates into .github/.
  8. Branch protection on main: require the rcheck and lint jobs.
  9. Release when ready: bump DESCRIPTION Version off 0.0.9000 and (optionally)
     submit to CRAN and/or open a conda-forge / bioconda recipe.
"""


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--name",
        required=True,
        help="new R package name: letters, digits and dots, starting with a "
        "letter (e.g. mypkg)",
    )
    parser.add_argument(
        "--summary",
        default="One-line summary of what this package does.",
        help="short description used in DESCRIPTION, README and package docs",
    )
    parser.add_argument(
        "--author", default=DEFAULT_AUTHOR, help="maintainer display name"
    )
    parser.add_argument("--email", default=DEFAULT_EMAIL, help="maintainer email")
    args = parser.parse_args(argv)
    if not VALID_NAME.match(args.name):
        parser.error(
            f"--name {args.name!r} is not a valid R package name "
            "(letters, digits and dots; start with a letter; no hyphen/underscore)"
        )
    if args.name in NAME_TOKENS:
        parser.error("--name must differ from the template placeholder 'packagename'")
    return args


def build_patterns(args: argparse.Namespace) -> list[tuple[re.Pattern[str], object]]:
    """Ordered (pattern, replacement) pairs; the name pattern comes first."""
    title = args.name[0].upper() + args.name[1:]
    mapping = {
        "packagename": args.name,
        "Packagename": title,
        "PACKAGENAME": args.name.upper(),
    }

    def name_repl(match: re.Match[str]) -> str:
        return mapping[match.group(0)]

    return [
        (re.compile("|".join(map(re.escape, NAME_TOKENS))), name_repl),
        (re.compile(re.escape(SUMMARY_TOKEN)), lambda m: args.summary),
        (re.compile(re.escape(DEFAULT_AUTHOR)), lambda m: args.author),
        (re.compile(re.escape(DEFAULT_EMAIL)), lambda m: args.email),
        # DESCRIPTION Title placeholder (kept verbatim from the template spec)
        (
            re.compile(re.escape("What the Package Does")),
            lambda m: f"{args.name}: {args.summary}",
        ),
    ]


def iter_text_files(root: Path, skip_self: bool = True):
    """Yield (path, text) for UTF-8 decodable files below root."""
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        if ".git" in path.parts or (skip_self and path.name == SELF_NAME):
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue  # binary or unreadable: leave untouched
        yield path, text


def rewrite_files(root: Path, patterns, self_path: Path) -> int:
    changed = 0
    for path, text in iter_text_files(root, skip_self=True):
        if path == self_path:
            continue
        new = text
        for pattern, repl in patterns:
            new = pattern.sub(repl, new)  # type: ignore[arg-type]
        if new != text:
            path.write_bytes(new.encode("utf-8"))
            changed += 1
    return changed


def rename_paths(root: Path, name_pattern: re.Pattern[str], mapping) -> int:
    renamed = 0
    paths = [
        p
        for p in root.rglob("*")
        if ".git" not in p.parts and p != root and p.exists()
    ]
    for path in sorted(paths, key=lambda p: len(p.parts), reverse=True):
        if not path.exists():
            continue
        new_name = name_pattern.sub(mapping, path.name)
        if new_name != path.name:
            target = path.with_name(new_name)
            if target.exists():
                sys.exit(f"refusing to rename {path}: {target} already exists")
            path.rename(target)
            renamed += 1
    return renamed


def find_leftovers(root: Path, patterns) -> list[str]:
    warnings = []
    for path, text in iter_text_files(root):
        hits = sorted({m.group(0) for pattern, _ in patterns for m in pattern.finditer(text)})
        if hits:
            warnings.append(f"  {path}: {', '.join(hits)}")
    return warnings


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    script = Path(__file__).resolve()
    root = script.parent
    patterns = build_patterns(args)

    files_changed = rewrite_files(root, patterns, script)
    renamed = rename_paths(root, patterns[0][0], patterns[0][1])

    print(f"Rewrote {files_changed} file(s), renamed {renamed} path(s) to '{args.name}'.")
    # Only the name and summary patterns can leave real leftovers; the author
    # patterns legitimately keep their default values when not overridden.
    leftovers = find_leftovers(root, patterns[:2])
    if leftovers:
        print("\nWARNING - template tokens still present in:")
        print("\n".join(leftovers))
    print(MANUAL_STEPS.format(name=args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
