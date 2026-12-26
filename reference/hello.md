# Say hello

Example function that ships with the template so the package builds,
tests and documents out of the box. Replace it with real logic.

## Usage

``` r
hello(name = "world")
```

## Arguments

- name:

  A single character string naming who or what to greet.

## Value

A named character string containing the greeting.

## Details

The declared `stats` dependency is used via
[`stats::setNames`](https://rdrr.io/r/stats/setNames.html) so R CMD
check reports no unused imports.

## Examples

``` r
hello("RECETOX")
#>           RECETOX 
#> "Hello, RECETOX!" 
```
