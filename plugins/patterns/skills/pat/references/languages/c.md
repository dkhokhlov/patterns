# C

Guidance for C, compiled as C. Do not apply C++ constructs to C.

## Detection and versions

- Files: `.c` and `.h` compiled by a C compiler (`cc`, `gcc`, `clang`).
- Build markers: `Makefile`, `CMakeLists.txt` (C targets, not CXX), `meson.build`, `configure.ac`.
- Resolve ambiguous `.h` from surrounding compilation targets and the compiler
  invoked, not by assuming C++. A header used only with `.c` is C.
- Track the language standard in effect (C11, C17, C23). Do not use C23
  features when the project targets C17. Read the build file or compiler flags.

## Organization and boundaries

- Split interface from implementation: public headers declare the API;
  implementation lives in `.c` translation units.
- Use opaque structs for information hiding: expose a forward-declared struct
  in the header and define it in the `.c` file. Callers obtain handles by
  pointer and never see the fields.
- Keep internal headers private (not installed, not included by callers).
- One responsibility per translation unit; group related functions into a module
  with a clear prefix naming convention.

## Ownership, errors, resources

- Make ownership explicit in names and comments: which caller is responsible for
  freeing each allocation. Prefer `*_create`/`*_destroy` or `*_acquire`/`*_release`
  pairs.
- Return errors explicitly. Prefer returning an error code (int or enum) and
  writing outputs through out-parameters. Document preconditions and failure
  modes in header comments.
- Clean up resources on every path. Use `goto cleanup` to a single cleanup label
  for multi-resource functions; it is idiomatic and clearer than nested checks.
- Prefer fixed-size buffers with bounded operations over unbounded `strcpy`/`sprintf`.
  Use `snprintf`, `strncpy` with explicit length, or size-tracked helpers.
- Check every allocation and I/O return. Free what you allocate.

## ABI and bounds

- Define a stable ABI for libraries: stable struct layouts (or opaque handles),
  documented size and alignment, explicit version fields where relevant.
- Do not expose standard-library types in a public ABI; they vary by platform.
- Respect array bounds and buffer sizes everywhere. Annotate with attributes
  (`__attribute__((nonnull))`, `_Nullable`/`_Nonnull`) where the project uses them.

## Idiomatic patterns (language-native)

- Function pointers for callbacks and strategy selection; a struct of function
  pointers gives a vtable-like interface without inheritance.
- Tags + switch for variant dispatch instead of class hierarchies.
- Prefer passing structs by pointer to avoid copies; pass scalars by value.
- Prefer compound-literal initialization and designated initializers (C99+) for
  readable construction.

## Build, tests, tools

- Use the project's existing build (Make, CMake, Meson). Do not mandate a
  different one. Keep build artifacts out of source.
- Test with the project's framework or a small harness. Compile with warnings
  (`-Wall -Wextra`) and sanitizers (`-fsanitize=address,undefined`) when
  available. Run the project's tests, not new ones, unless a test is requested.
- Use the configured formatter if present.

## Pitfalls

- Undefined behavior: out-of-bounds access, use-after-free, null dereference,
  signed overflow, data races. Sanitizers and static analyzers catch most.
- Implicit function declarations (silently wrong in older C; error in C23).
- Macro pitfalls: side-effect double evaluation, missing parentheses, hygiene.
  Prefer `static inline` functions over macros where possible.
- `strncpy` does not null-terminate when the source fills the buffer.

## References

- cppreference C reference: https://en.cppreference.com/w/c
- CMake tutorial: https://cmake.org/cmake/help/latest/guide/tutorial/index.html
- ISO C standards: https://www.open-std.org/jtc1/sc22/wg14/
