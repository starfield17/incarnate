# Change tiers

## Contents

- [The config](#the-config)
- [The classifier](#the-classifier)
- [What each tier actually requires](#what-each-tier-actually-requires)
- [Cases that look ambiguous and are not](#cases-that-look-ambiguous-and-are-not)
- [When the tier rises mid-task](#when-the-tier-rises-mid-task)

The tier is a property of the diff. It is not a judgment about how big or risky the change feels, because that judgment is made by the party who wants the change to be small, and it is always rounded down.

## The config

`tools/tiers.txt` — one entry per line. Normal kinds use `kind  glob`; `module-root` uses a directory whose first-level children are modules. Fill it in once, from the repository's actual layout.

```text
# Module roots — adding/removing a first-level child is tier 4.
module-root src/modules

# Tier 4 — architecture policy itself.
structure  .importlinter
structure  .dependency-cruiser.cjs
structure  tools/boundaries.yaml
structure  cmake/CheckPolicy.cmake
structure  .clang-tidy

# Tier 3 — contract. Someone outside this module or repository process depends on it.
contract   src/modules/*/index.ts
contract   src/modules/*/public.py
contract   src/modules/*/include/**
contract   src/modules/*/exports.map
contract   **/openapi.yaml
contract   **/*.proto
contract   migrations/**
contract   **/schema.sql
contract   src/api/**
contract   Cargo.toml
contract   **/Cargo.toml
contract   go.mod
contract   **/go.mod
contract   package.json
contract   pyproject.toml

# Tier 2 — the measurement itself.
test       tests/**
test       **/test_*.py
test       **/*_test.go
test       **/*.test.ts
test       **/*.spec.ts
test       **/*_test.c
test       **/*_test.cc
test       **/*_test.cpp
test       **/*_test.cxx
test       cmake/TestRegistration.cmake

# Everything else is tier 1.
```

Getting the `contract` list right is most of the value here, and it is the part only this repository knows. If [Skeleton](../skeleton/guide.md) has already run, the public surface files named in each module's `AGENTS.md` are exactly this list — copy them over. `module-root` entries name directories whose first-level children are architectural modules; a new or removed child is mechanically tier 4.

For C/C++, register actual public headers (including `.hpp` or template implementation files) and export lists, not every `.h` file. Match the repository's test naming and helper paths to [verification.md](verification.md). In CMake, register mixed build files at their highest applicable tier rather than assigning every `CMakeLists.txt` tier 4 by default.

## The classifier

Run the bundled classifier in [scripts/classify_change.py](../../../scripts/classify_change.py) directly against the repository (or copy it to `tools/classify_change.py`):

```bash
python3 <skill-dir>/scripts/classify_change.py [base-ref] [config-path]
```

The exit code is the tier for `2`, `3`, and `4`, and `0` for tier 0 or tier 1 — so a non-zero exit means "this needs more than just doing it":

```bash
python3 <skill-dir>/scripts/classify_change.py || echo "not a tier-1 change"
```

Run it **twice** — once against the plan, once against the finished diff. The second run catches the change that grew.

## What each tier actually requires

**Tier 1 · internal.** No process. Make the change, run the existing gates. The absence of ceremony is the point: a tier system whose cheapest lane still costs a document will be bypassed for small changes, and small changes are most changes.

**Tier 2 · behavior.** The rule is ordering, not approval. Change the tests first, in their own commit, and watch them fail for the reason you expect. Then implement. When the test and the implementation move in one commit, nothing distinguishes "I changed the expected behavior" from "I made the assertion match whatever the code now does," including for the agent writing it.

**Tier 3 · contract.** Stop and produce three things before touching anything: the list of call sites (`rg` or symbol-reference tools, not memory), what breaks for each, and whether the change is additive or breaking. Additive changes to a surface with a handful of internal callers are usually fine to proceed on after saying so. For breaking changes, seek a human decision if the task has not already authorized the break. Adding one function to a public surface **is** a tier-3 change; the size of the addition is not the issue, the permanence of the promise is.

**Tier 4 · structure.** Re-enter [Skeleton](../skeleton/guide.md) before implementing the structural part. After Skeleton establishes the boundary and its executable check, return to Metabolism for the implementation.

## Cases that look ambiguous and are not

| Situation | Tier | Why |
|---|---|---|
| Fixing a bug that a test asserted the wrong behavior for | 2 | The test changes. It changes first, and the commit says what was wrong about it |
| Adding a test for existing untested code | 2, trivially | Only tests move. Nothing to serialize against |
| Renaming a private function used in 30 places | 1 | Nothing crosses a boundary; the compiler or test suite is the gate |
| Renaming an exported function with one internal caller | 3 | It is on the surface. Cheap to do, still tier 3 |
| Bumping a dependency version | 3 | Behavior arrives from outside with nobody reading the diff |
| Adding a feature flag defaulting to off | 1 | Until something reads it across a boundary |
| Deleting a module nobody imports | 4 | The module set is the structure |
| Changing a config default in production | 3 | Config is a contract with the deployment, and it has no test |
| Editing a check or test that cites a `SPEC.md` ID (`# N2 ← S2`) | 2 at least | It is the measurement of a decision; it changes only when the decision did |
| Editing the Soul block in `SPEC.md` | — | Not a tier: the user owns it. Agents propose amendments; see [soul.md](../../soul.md) |

## When the tier rises mid-task

The correct move is to stop, not to finish and disclose. Concretely: keep the tier-1 part if it stands alone and is worth landing, revert the rest, and report — "this needs a change to `modules/export`'s public surface because X; here are the callers; do you want it?"

"I was already almost done" is the argument that eventually consumes every boundary in the repository. It is also always true, which is what makes it useless as a criterion.
