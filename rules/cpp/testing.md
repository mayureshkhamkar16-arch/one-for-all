# C++: testing
Load with rules/cpp.md when the task touches testing.

## Do
- Use GoogleTest (`TEST`, `TEST_F`, `EXPECT_EQ`, `ASSERT_EQ`) or Catch2 v3 (`TEST_CASE`, `SECTION`, `REQUIRE`).
- Register GoogleTest cases with `gtest_discover_tests(target)` so `ctest` sees each one.
- Use `TEST_P` with `INSTANTIATE_TEST_SUITE_P` for table cases.
- Use `ASSERT_*` when continuing would crash; `EXPECT_*` otherwise.
- Mock interfaces with GoogleMock `MOCK_METHOD`; inject them through constructors or template parameters.
- Check contracts at compile time with `static_assert` and concepts.
- Use death tests (`EXPECT_DEATH`) for documented aborts.
- Build a test preset with ASan and UBSan and another with TSan for concurrent code.
- Synchronise threaded tests with `std::latch` and `std::barrier`.
- Measure coverage with `--coverage` and `gcovr`.
- Shake out order dependence with `--gtest_shuffle --gtest_repeat=20`.
- Build and test with both GCC and Clang in CI.

## Avoid
- `#define private public` to reach internals. Test through the public API.
- `std::this_thread::sleep_for` to wait for threads.
- Tests that pass only with uninitialised memory or a specific allocator.
- Mocking concrete classes. Extract an interface.
- Benchmarks inside unit tests. Keep them in a separate target.

## Check
- `ctest --test-dir build --output-on-failure -j8`
- `./build/tests --gtest_shuffle --gtest_repeat=20`
- `gcovr -r . --fail-under-line 80`
