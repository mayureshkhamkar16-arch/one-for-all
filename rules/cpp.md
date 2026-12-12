# Rules: C++ (C++20, CMake)

Load when the task touches C++. Apply on top of the field skill, never instead of it.

- C++20 on new work, C++17 on legacy. Pin one compiler version per target; build with CMake 3.20 plus and presets.
- Compile with `-Wall -Wextra -Wpedantic -Werror` plus `-Wconversion -Wshadow`; run `clang-tidy` and `clang-format` on every PR.
- RAII for every resource: `std::unique_ptr` via `std::make_unique`, no raw `new` or `delete`; `std::shared_ptr` only for real shared ownership.
- Rule of zero; when a type owns a resource, define all five special members and mark moves `noexcept`.
- `const` by default, `constexpr` where possible, `enum class` over plain enums, `explicit` single-argument constructors.
- Non-owning parameters as `std::string_view` and `std::span`; never return either pointing at a temporary.
- Errors: exceptions or `std::expected` (C++23) consistently per module; mark error-returning functions `[[nodiscard]]`.
- No undefined behaviour: run ASan and UBSan in CI, TSan on threaded code.
- Threads: `std::jthread` with `std::stop_token`; `std::atomic` for flags and counters, `std::mutex` with `std::scoped_lock` for the rest.
- Tests with GoogleTest or Catch2 through `ctest`; benchmarks with Google Benchmark.
