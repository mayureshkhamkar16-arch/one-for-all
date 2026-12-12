# C++: security
Load with rules/cpp.md when the task touches security.

## Do
- Harden release builds: `-O2 -D_FORTIFY_SOURCE=3 -fstack-protector-strong -fstack-clash-protection -fPIE -pie -Wl,-z,relro,-z,now`.
- Define `_GLIBCXX_ASSERTIONS` (libstdc++) or the libc++ hardening mode to bounds-check standard containers.
- Use `std::string`, `std::vector` and `std::array`; use `.at()` or explicit checks for indexes from input.
- Pass buffers as `std::span<const std::byte>` with their size, never a bare pointer.
- Format with `std::format` (C++20) or `snprintf`; never pass user data as a format string.
- Detect overflow on untrusted arithmetic with `__builtin_add_overflow` and `__builtin_mul_overflow`.
- Enable `-Wconversion -Wsign-conversion` and use brace initialisation to catch narrowing.
- Fuzz every parser with libFuzzer: `LLVMFuzzerTestOneInput` built with `-fsanitize=fuzzer,address,undefined`.
- Use vetted crypto (libsodium, OpenSSL 3 EVP APIs); never write your own primitives.
- Get secure randomness from `getrandom(2)` or `randombytes_buf`; `std::random_device` is not guaranteed secure.
- Wipe secrets with `explicit_bzero` or `OPENSSL_cleanse`; plain `memset` may be optimised away.
- Launch processes with `posix_spawn` or `execve` and an argv array.

## Avoid
- `strcpy`, `strcat`, `sprintf`, `gets`. Use `std::string` or bounded functions.
- `system()` and `popen()` with interpolated input.
- Type punning with `reinterpret_cast`. Use `std::bit_cast` or `std::memcpy`.
- Returning `std::string_view` or references to locals or temporaries.
- Unchecked `operator[]` with indexes from input.

## Check
- `cmake -B build -DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer" && cmake --build build && ctest --test-dir build`
- `clang-tidy -checks='bugprone-*,cert-*,clang-analyzer-security.*' src/*.cpp -- -std=c++20`
- `cppcheck --enable=warning,portability --error-exitcode=1 src`
- `checksec --file=./build/app` shows RELRO, canary, NX and PIE.
