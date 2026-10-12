# C

Use translation-unit linkage and opaque types for implementation privacy, target-scoped headers and dependencies for build structure, and compiler diagnostics for static contracts. A directory or header guard is not an ownership boundary.

## Boundaries

Keep helpers and file-local data `static`. Expose an incomplete type in the public header; define its fields only in the owner's implementation:

```c
/* include/upload/upload.h — inside a header guard */
typedef struct upload upload;
/* Returns NULL on allocation failure; caller owns the result. */
upload *upload_create(void);
/* Accepts NULL; releases the handle. No use after destruction. */
void upload_destroy(upload *value);

/* src/upload.c — after including upload/upload.h */
struct upload { unsigned attempts; };
```

Outside code cannot access fields through that incomplete declaration. C still permits casts, forged declarations and invalid pointers; the API must state who owns a handle, when it is valid, and how failure affects it. Test those semantics.

In a CMake project, merge this into the existing owner target (CMake 3.16+, GCC/Clang example):

```cmake
add_library(upload STATIC src/upload.c)
target_include_directories(upload
  PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include"
  PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
set_target_properties(upload PROPERTIES
  C_STANDARD 17 C_STANDARD_REQUIRED YES C_EXTENSIONS NO)
target_compile_options(upload PRIVATE
  -Wall -Wextra -Wpedantic -Werror
  -Wstrict-prototypes -Wmissing-prototypes
  -Werror=implicit-function-declaration -Wswitch-enum)
```

Link consumers to `upload`; declare actual dependency targets with `target_link_libraries` and the appropriate `PRIVATE`/`PUBLIC` scope. Keep internal headers out of the public include tree; avoid a repository-wide include path. Apply the diagnostic policy to owned consumers and tests too, using the existing build convention rather than imposing it on third-party code.

`PRIVATE` include directories are not exported to consumers; they do not prevent `#include "../src/private.h"`, an absolute include, or a new include path. Link dependencies are not a complete forbidden-edge policy either. When that policy matters, use the existing checker on resolved includes and build-target dependencies under the real compiler flags. A spelling-only scan misses macros, relative paths and conditional includes; [fallback.md](fallback.md) is only an interim detector for demonstrated forms. Do not describe hidden shared-library symbols or static archive boundaries as header privacy.

## Static and runtime checks

Pin the compiler, language standard and build configuration. Validate flags for that compiler; MSVC needs its own warning/analyzer settings, not these GCC/Clang options. Compile public headers through small consumers and check supported preprocessor/target combinations. A successful build of one configuration says nothing about an excluded `#if` branch.

Use the existing analyzer with actual compilation flags. With Clang tooling, generate `compile_commands.json` using a supported CMake generator (`-DCMAKE_EXPORT_COMPILE_COMMANDS=ON`) and run selected `clang-analyzer-*` checks via clang-tidy on owned translation units; make selected warnings block the gate. Missing tooling or missing translation units is not a clean result.

For supported test platforms, use a separate build with `-fsanitize=address,undefined -fno-sanitize-recover=undefined -fno-omit-frame-pointer -g` at compilation and the sanitizer flags at final linking. Execute the tests: instrumentation without execution is no observation. ASan/UBSan detect supported failures on exercised paths; they do not prove memory safety or race freedom. Use a separate ThreadSanitizer build for relevant concurrency paths where supported; do not combine it with ASan.

Compose build, analysis, tests and the boundary check into the existing public check command. For an existing CMake/CTest project (CTest 3.26+ for `--no-tests=error`):

```text
cmake -S . -B build -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
cmake --build build
ctest --test-dir build --output-on-failure --no-tests=error
<existing analyzer and boundary commands>
```

For multi-configuration generators, select the same configuration with `cmake --build ... --config <cfg>` and `ctest ... -C <cfg>`. With older CTest, explicitly fail on zero discovered tests in the existing wrapper.

## Escape hatches and probes

Review new pointer casts, unchecked sizes/conversions, ignored status returns, warning pragmas, `-Wno-*`, analyzer/sanitizer exclusions, expanded include paths and exported declarations. Raw bytes must be parsed into domain values; casting a buffer to a struct validates neither its length nor its representation.

In a disposable fixture, show that public API use passes, field access on the opaque handle fails, and an undeclared call or a missing enum case blocks compilation. If an include/dependency checker enforces the policy, separately show a forbidden edge fails and an allowed edge passes. Run a representative invalid memory access through the sanitizer gate and confirm a non-zero exit with the intended diagnostic. Restore only probe edits.

Sources: [CMake include scopes](https://cmake.org/cmake/help/latest/command/target_include_directories.html), [link scopes](https://cmake.org/cmake/help/latest/command/target_link_libraries.html), [CTest](https://cmake.org/cmake/help/latest/manual/ctest.1.html), [Clang diagnostics](https://clang.llvm.org/docs/DiagnosticsReference.html), [clang-tidy](https://clang.llvm.org/extra/clang-tidy/index.html), [ASan](https://clang.llvm.org/docs/AddressSanitizer.html), [UBSan](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html).
