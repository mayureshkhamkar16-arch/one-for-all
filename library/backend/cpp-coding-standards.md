---
name: cpp-coding-standards
description: Write safe modern C++20 with RAII, value semantics, clear ownership, sanitizers and static analysis; use when writing or reviewing C++ backend or systems code.
category: backend
triggers: [c++, cpp, modern c++, raii, smart pointers, clang-tidy, c++20, cpp review]
agents: [language-reviewer, code-review-jury, speed-engineer]
---
# Modern C++ coding standards

C++ code where resources are owned by objects, memory errors are caught by tools early and the build is warning-free.

## When to use
- Writing C++ services, libraries or performance-critical components.
- Reviewing C++ for safety and style.
- Modernizing C++98 or C-style code.

## Steps
1. Target C++20 (or 23) in CMake: `set(CMAKE_CXX_STANDARD 20)` and `set(CMAKE_CXX_STANDARD_REQUIRED ON)`. Compile with `-Wall -Wextra -Wpedantic -Werror` (or `/W4 /WX` on MSVC).
2. Format with `clang-format` and lint with `clang-tidy` enabling `bugprone-*`, `modernize-*`, `performance-*`, `cppcoreguidelines-*` checks, tuned per project.
3. RAII everywhere: resources live in objects whose destructors release them. No naked `new` and `delete`; use `std::make_unique` and `std::make_shared`.
4. Ownership in types: `std::unique_ptr<T>` for sole ownership, `std::shared_ptr<T>` only when ownership is truly shared, raw pointers and references as non-owning views. Pass `std::string_view` and `std::span<const T>` for read-only inputs.
5. Follow the rule of zero: let members manage resources so you write no destructor or copy operations. If you must write one, define or delete all five.
6. Prefer value types and `const` by default; mark single-argument constructors `explicit`; use `enum class`.
7. Errors: exceptions for exceptional failures, or `std::expected<T, E>` (C++23) or a similar result type for expected failures. Mark non-throwing functions `noexcept`, especially move operations.
```cpp
[[nodiscard]] std::expected<Config, std::string> load_config(const std::filesystem::path& p);
```
8. Use standard algorithms and ranges over raw loops; use `std::array`, `std::vector` and `.at()` in non-hot paths for bounds checks.
9. Concurrency: `std::jthread` with `std::stop_token`, `std::mutex` with `std::scoped_lock`, `std::atomic` for simple counters. Document which data each mutex guards.
10. Run sanitizers in CI: AddressSanitizer and UndefinedBehaviorSanitizer (`-fsanitize=address,undefined`), ThreadSanitizer (`-fsanitize=thread`) in a separate job.
11. Manage dependencies with a package manager (vcpkg or Conan) and pinned versions; avoid vendored copies without a version record.

## Checks (done when)
- Build passes with warnings as errors on all target compilers.
- `clang-tidy` reports no new findings.
- ASan, UBSan and TSan jobs pass on the test suite.
- No owning raw pointers or manual `delete` in new code.
- Public functions returning error-carrying values are `[[nodiscard]]`.

## Pitfalls
- Returning references or `string_view` to temporaries or local variables, causing dangling access.
- Iterator invalidation after `push_back` or `erase` while looping.
- Signed integer overflow and uninitialized variables, which are undefined behavior; initialize everything.
- `std::shared_ptr` cycles leaking memory; break with `std::weak_ptr`.
- Data races on non-atomic flags shared between threads.
