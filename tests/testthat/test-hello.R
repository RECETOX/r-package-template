test_that("hello() greets by name", {
  expect_equal(hello("RECETOX"), c(RECETOX = "Hello, RECETOX!"))
})

test_that("hello() defaults to the world", {
  expect_equal(hello(), c(world = "Hello, world!"))
})

# CI self-skip pattern (mirrors the Python template): a test that cannot run
# on CI skips itself with a stated reason, instead of failing the default
# matrix or being deleted. See DEVELOPMENT.md.
test_that("a check that needs the lab network self-skips on CI", {
  skip_if(Sys.getenv("CI") != "", "not available on hosted CI runners")
  expect_true(nchar(hello("CI")) > 0)
})
