#' Say hello
#'
#' Example function that ships with the template so the package builds,
#' tests and documents out of the box. Replace it with real logic.
#'
#' The declared `stats` dependency is used via `stats::setNames` so R CMD
#' check reports no unused imports.
#'
#' @param name A single character string naming who or what to greet.
#' @return A named character string containing the greeting.
#' @examples
#' hello("RECETOX")
#' @export
hello <- function(name = "world") {
  stats::setNames(paste0("Hello, ", name, "!"), name)
}
