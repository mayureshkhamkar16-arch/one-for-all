# C++: patterns
Load with rules/cpp.md when the task touches patterns.

## Do
- Follow the rule of zero; let members manage resources.
- Own with `std::unique_ptr`, observe with references or raw non-owning pointers.
- Pass sinks by value and `std::move` them; read-only inputs by `const&`, `std::string_view` or `std::span`.
- Model optional values with `std::optional`, alternatives with `std::variant` plus `std::visit`, fallible results with `std::expected`.
- Constrain templates with concepts (`template <std::integral T>`).
- Use `std::ranges` algorithms and views instead of hand-written loops where clearer.
- Mark move constructors and move assignments `noexcept`.
- Use `std::chrono` types and strong typedefs for units.
- Hide implementation behind PIMPL when ABI stability matters.
- Prefer composition and type erasure over deep inheritance.
- Keep headers minimal; forward declare; never `using namespace std;` in a header.
- Use `constexpr` and `consteval` for values known at compile time.

## Avoid
- Macros for constants or functions. Use `constexpr` and inline functions.
- `std::shared_ptr` by default. Most ownership is unique.
- Output parameters. Return a struct or `std::tuple`.
- Singletons and mutable globals.
- C-style casts. Use the named casts.

## Check
- `clang-tidy -checks='modernize-*,cppcoreguidelines-*,readability-*' src/*.cpp -- -std=c++20`
- `clang-format --dry-run --Werror src/*.cpp include/*.hpp`
- `include-what-you-use` on changed files.
