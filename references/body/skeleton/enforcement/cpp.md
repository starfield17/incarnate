# C++

Use access control and translation-unit linkage for implementation privacy, target-scoped public headers for build structure, and types that carry state and resource ownership. Namespaces and folders do not restrict dependencies.

## Boundaries

Expose a small public header surface. Keep representation private; use an unnamed namespace for translation-unit helpers. A PImpl can keep implementation dependencies out of public headers when that separation pays for its allocation and indirection; it is not a required wrapper for every class.

In an existing CMake project, merge into the owner target (CMake 3.16+, GCC/Clang example):

```cmake
add_library(upload STATIC src/upload.cpp)
target_include_directories(upload
  PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include"
  PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src")
set_target_properties(upload PROPERTIES
  CXX_STANDARD 17 CXX_STANDARD_REQUIRED YES CXX_EXTENSIONS NO)
target_compile_options(upload PRIVATE
  -Wall -Wextra -Wpedantic -Werror -Wswitch-enum)
```

C++17 is the minimum for the `std::variant` example below; retain a repository's newer standard. If public headers require C++17, also declare `target_compile_features(upload PUBLIC cxx_std_17)` so consumers inherit that requirement. Link actual dependency targets with `target_link_libraries`: `PUBLIC` when consumers need their usage requirements, `PRIVATE` for implementation-only use. A static library's private link dependency may still reach the final link; `PRIVATE` is not an absolute dependency firewall.

The include/dependency coverage limits and compilation-database setup in [c.md](c.md) also apply here: relative or absolute includes bypass include-directory scoping, and configured build edges do not encode every forbidden edge. Use the existing resolved-include/build-graph checker where needed. C++ `private` protects member access, not module dependencies; friendship, public-header re-exports, templates and build-configuration changes need review. Adopt C++ modules only when the installed toolchain/build supports the actual targets; do not assume they remove the need to check dependency direction.

## Static contracts

One type per real state and an explicit visitor make missing handling fail compilation:

```cpp
#include <variant>

struct Queued {};
struct Sending { unsigned attempt; };
struct Done {};
using Upload = std::variant<Queued, Sending, Done>;

struct IsTerminal {
    bool operator()(const Queued&) const { return false; }
    bool operator()(const Sending&) const { return false; }
    bool operator()(const Done&) const { return true; }
};

bool is_terminal(const Upload& value) {
    return std::visit(IsTerminal{}, value);
}
```

Adding a distinct alternative without an overload makes this visitor ill-formed. A generic catch-all or implicit conversion to an existing handled type can defeat that signal. `std::variant` can become valueless after a throwing type-changing operation; keep alternatives/updates non-throwing when practical, or decide that failure explicitly. For enum switches, `-Wswitch-enum` diagnoses missing enumerators even with a `default`; it does not validate an integer cast to an enum.

Use RAII values and `std::unique_ptr` for exclusive ownership; `std::shared_ptr` only where shared lifetime actually exists. Neither establishes validity of borrowed pointers, references, `std::string_view` or `std::span` (C++20), nor race freedom. Distinct ID/unit structs prevent implicit mix-ups; parse external representations once at the boundary. Mark important status results `[[nodiscard]]` and make ignored-result diagnostics block the configured build. Expected failures can use the repository's result type (`std::expected` requires C++23); exception-based code still needs stated partial-failure and retry semantics.

## Checks and probes

Apply the warning policy to owned sources, public-header consumers and tests. Pin compiler/standard/analyzer versions and run with deployment-relevant defines and targets. In clang-tidy, select existing bug-finding checks such as `clang-analyzer-*`, `bugprone-use-after-move` and `bugprone-dangling-handle`, with warnings-as-errors for the selected checks; do not turn every style rule into a gate. Analysis must use the real compilation database and include the owned translation units.

Reuse the CMake/CTest command shape and separate ASan/UBSan test build in [c.md](c.md); compile and final-link the instrumentation, then run tests. Use ThreadSanitizer separately for supported concurrency-sensitive paths. Sanitizers only observe exercised paths; successful compilation, RAII and passing tests do not establish general memory safety.

In a disposable fixture, prove valid public use passes, access to a private member fails, and a new variant alternative without a visitor overload fails. Also prove an ignored `[[nodiscard]]` result blocks the warning gate. Test a forbidden include/dependency edge separately from member privacy, with an allowed edge as the control. Save/restore only probe edits.

Review casts, borrowed lifetimes, manual allocation/deallocation, new `friend` declarations, warning/analyzer suppressions, sanitizer exclusions and visibility/include-path expansion. A `reinterpret_cast`, an enum cast or an assertion is not boundary validation. Fold these checks into the existing public check command rather than creating a parallel workflow.

Sources: [CMake build interfaces](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html), [Clang diagnostics](https://clang.llvm.org/docs/DiagnosticsReference.html), [clang-tidy](https://clang.llvm.org/extra/clang-tidy/index.html), [variant visitation](https://eel.is/c++draft/variant.visit), [variant construction](https://eel.is/c++draft/variant.ctor).
