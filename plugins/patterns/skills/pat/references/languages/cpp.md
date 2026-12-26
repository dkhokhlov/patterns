# C++

Guidance for C++, separate from C. Do not apply C idioms (opaque structs by
default, manual cleanup) where C++ has a better native mechanism.

## Detection and versions

- Files: `.cpp`, `.cc`, `.cxx`, `.hpp`, `.hxx`, `.C`. Headers used with C++.
- Build markers: `CMakeLists.txt` (CXX targets), `Makefile`, `meson.build`,
  `BUILD` (Bazel), `*.vcxproj`.
- Track the standard in effect (C++17, C++20, C++23). Read build flags or
  `CMAKE_CXX_STANDARD`. Do not use C++23 features when the project targets C++17.

## Organization and boundaries

- Public headers declare the API; implementation in `.cpp` translation units.
- Use the PIMPL idiom to hide implementation details and stabilize ABI when a
  stable binary interface matters.
- Use namespaces to avoid collisions; do not place code in the global namespace
  or `using namespace` in headers.
- Prefer value semantics and small, composable types. Use `std::unique_ptr` for
  exclusive ownership and `std::shared_ptr` only when shared ownership is real.
- Separate template code (header-only) from non-template code (in `.cpp`).

## RAII, ownership, lifetimes

- RAII is the core idiom: every resource (memory, file, lock, socket) is owned
  by an object whose destructor releases it. Prefer this to manual cleanup.
- Use `std::vector`, `std::string`, `std::array` over C arrays and manual
  allocation. Use `std::lock_guard`/`std::scoped_lock` over manual lock/unlock.
- Move semantics: pass large objects by `std::move` or by `const&`; pass by
  value when the function will own a copy.
- Avoid new/delete in application code; use `make_unique`/`make_shared` when
  dynamic allocation is needed.

## Types, errors, exceptions

- Use strong types and `enum class` over plain enums and macros.
- Prefer `std::optional` for optional values, `std::variant` for tagged unions.
- Follow the project's exception policy. If exceptions are disabled (embedded,
  game engines, some libraries), use `std::expected`-style or status codes and
  document it. Do not mix policies in a module.
- `noexcept` where a function genuinely cannot throw and for move operations.

## Templates and concepts

- Use templates for generic, zero-overhead-abstraction code. Use concepts
  (C++20+) to constrain templates and produce readable diagnostics.
- Do not template a function that has only one realistic use; that is YAGNI.
- Prefer `constexpr`/`consteval` for compile-time computation where it
  simplifies runtime code without obscuring it.

## STL, linkage, ABI

- Prefer the standard library over hand-rolled equivalents unless a measured
  reason exists.
- Be aware ABI matters across shared-library boundaries: STL types in a public
  interface, inlining, and compiler/standard differences all affect it. PIMPL
  or a C-style ABI boundary isolates this.

## Build, tests, sanitizers

- Use the project's build and test tooling. Do not mandate a different one.
- Compile with warnings and run sanitizers (`-fsanitize=address,undefined`)
  when available. Use the configured formatter (clang-format) if present.
- Prefer `googletest`, `Catch2`, or the project's existing framework. Do not
  introduce a new test framework without reason.

## Pitfalls

- Undefined behavior: same family as C plus virtual-call issues, dangling
  references to temporaries, iterator invalidation.
- Object slicing when passing polymorphic types by value.
- Static initialization order across translation units; prefer function-local
  statics.
- False sharing and cache issues in performance-sensitive concurrent code.

## References

- C++ Core Guidelines: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines
- cppreference C++: https://en.cppreference.com/w/cpp
- CMake tutorial: https://cmake.org/cmake/help/latest/guide/tutorial/index.html
