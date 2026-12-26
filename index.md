# packagename

{{SUMMARY}}

[![R-CMD-check](https://github.com/RECETOX/packagename/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RECETOX/packagename/actions/workflows/ci.yml)
[![CRAN
status](https://www.r-pkg.org/badges/version/packagename)](https://CRAN.R-project.org/package=packagename)
[![Docs](https://img.shields.io/badge/docs-pkgdown-blue)](https://RECETOX.github.io/packagename/)
[![codecov](https://codecov.io/gh/RECETOX/packagename/graph/badge.svg?branch=main)](https://codecov.io/gh/RECETOX/packagename)
[![CodeQL](https://github.com/RECETOX/packagename/actions/workflows/codeql.yml/badge.svg)](https://github.com/RECETOX/packagename/security/code-scanning)

## Template setup

This repository is a GitHub **template** for RECETOX R packages. In a
copy of it:

1.  Run `python configure.py --name mypackage --summary "What it does"`
    (optional `--author` / `--email`) to rename every placeholder and
    path.
2.  Follow the checklist the script prints (git init, GitHub repo,
    GitHub Pages for pkgdown, Codecov, DESCRIPTION fields).
3.  Delete `configure.py`.

The badges above point at the template itself; they start working once
the renamed repository is pushed under `RECETOX/`. The bioconda badge
from the org README template can be re-added once a conda recipe exists.

## Installation

``` r

# Stable release (once on CRAN)
install.packages("packagename")

# Development version
pak::pak("RECETOX/packagename")
```

If packagename is distributed via conda (pick the channel that provides
it):

``` sh
conda install -c conda-forge r-packagename   # or: -c bioconda
```

## Quickstart

``` r

library(packagename)
hello("RECETOX")
```

## Documentation

The function reference and vignettes live at
<https://RECETOX.github.io/packagename/>.

## Development

Contributions are welcome. See
[CONTRIBUTING.md](https://RECETOX.github.io/packagename/CONTRIBUTING.md)
for the contribution flow and
[DEVELOPMENT.md](https://RECETOX.github.io/packagename/DEVELOPMENT.md)
for the local setup. CI is a thin caller of the shared reusable
workflows in
[RECETOX/github-actions](https://github.com/RECETOX/github-actions).

## Citation

If you use packagename in your research, please cite it as described in
[CITATION.cff](https://RECETOX.github.io/packagename/CITATION.cff).

## License

This project is licensed under the MIT License - see
[LICENSE](https://RECETOX.github.io/packagename/LICENSE).
