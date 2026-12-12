---
name: cpp-testing
description: Test C++ code with GoogleTest or Catch2 via CTest, mocks, sanitizers, fuzzing and coverage; use when adding or improving tests in C++ projects.
category: backend
triggers: [c++ tests, googletest, gtest, catch2, ctest, libfuzzer, cpp testing, gmock]
agents: [tdd-loop, test-swarm]
---
# C++ testing

A C++ test suite wired into CMake and CTest that runs under sanitizers, includes fuzz targets for parsers and reports coverage.

## When to use
- Adding unit tests to a C++ library or service.
- Setting up CI testing for a CMake project.
- Hunting memory bugs and crashes with sanitizers and fuzzing.

## Steps
1. Pull a test framework with CMake `FetchContent` or your package manager (vcpkg, Conan): GoogleTest with GoogleMock, or Catch2 v3.
2. Wire tests into CTest:
```cmake
enable_testing()
add_executable(core_tests tests/price_test.cpp)
target_link_libraries(core_tests PRIVATE core GTest::gtest_main)
include(GoogleTest)
gtest_discover_tests(core_tests)
```
3. Write focused tests named by behavior: `TEST(Price, RejectsNegativeAmount)`. Use `EXPECT_*` for checks that can continue and `ASSERT_*` when later lines depend on the result.
4. Use fixtures (`TEST_F`) for shared setup and parameterized tests (`TEST_P` with `INSTANTIATE_TEST_SUITE_P`) for input tables. In Catch2, use `SECTION` and `GENERATE`.
5. Design for testability: inject interfaces or templates for clocks, file systems and network; mock with `MOCK_METHOD` in GoogleMock only at those boundaries.
6. Compare floating point with `EXPECT_NEAR` or `EXPECT_DOUBLE_EQ`, never `==`.
7. Test error paths: `EXPECT_THROW(fn(), std::invalid_argument)` or checks on returned error values.
8. Run tests under sanitizers in CI with separate build presets: ASan plus UBSan, and TSan for concurrent code.
9. Fuzz parsers and decoders with libFuzzer: `extern "C" int LLVMFuzzerTestOneInput(const uint8_t* data, size_t size)`, built with `-fsanitize=fuzzer,address`; commit a seed corpus and run time-boxed in CI.
10. Coverage with `--coverage` (gcov or lcov) or Clang source-based coverage (`-fprofile-instr-generate -fcoverage-mapping`), reviewed on changed files.
11. Run `ctest --output-on-failure -j` locally and in CI; use `--repeat until-fail:20` (CMake 3.17+) to expose flaky tests.

## Checks (done when)
- `ctest` discovers and passes all tests in Debug and Release builds.
- Sanitizer jobs pass with no reports.
- Parsers and decoders have fuzz targets with a committed corpus.
- Every bug fix adds a regression test.
- Flaky tests are fixed, not retried, after `--repeat until-fail` exposes them.

## Pitfalls
- Testing only Debug builds, missing optimizer-exposed undefined behavior; run Release tests too.
- Mocking concrete classes without virtual methods, so mocks never take effect.
- Sharing global singletons across tests, causing order-dependent failures.
- Sleeping in tests to wait for threads; synchronize with futures, latches or condition variables.
- Ignoring sanitizer findings in third-party code instead of reporting or suppressing them explicitly.
