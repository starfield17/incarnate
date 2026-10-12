# Change tiers

The tier is a property of the diff. It is not a judgment about how big or risky the change feels, because that judgment is made by the party who wants the change to be small, and it is always rounded down.

## The config

`tools/tiers.txt` — one entry per line. Normal kinds use `kind  glob`; `module-root` uses a directory whose first-level children are modules. Fill it in once, from the repository's actual layout.

```text
# Module roots — adding/removing a first-level child is tier 4.
module-root src/modules
# module-root packages
# module-root crates

# Tier 4 — architecture policy itself.
structure  .importlinter
structure  .dependency-cruiser.js
structure  tools/boundaries.yaml
structure  tools/dependency-policy.yaml
# C/C++ examples — use the repository's actual policy paths.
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

Getting the `contract` list right is most of the value here, and it is the part only this repository knows. If Skeleton has already run, the public surface files named in each module's `AGENTS.md` are exactly this list — copy them over. `module-root` entries name directories whose first-level children are architectural modules; a new or removed child is mechanically tier 4. This closes the common gap where the prose says 'new module = structure' but the classifier cannot see it.

For C/C++, the `include/**` example assumes an exclusively public header tree; register actual public headers (including `.hpp` or template implementation files) and export lists, not every `.h` file. Match the repository's test naming and helper paths to [verification.md](verification.md). Public signatures, exposed layouts and exported symbols can change an API/ABI contract even when this repository's callers still compile.

CMake files may mix ordinary source lists, test registration and dependency/check policy. Classify by the responsibility changed: test registration is at least tier 2; dependency direction, public include scope or compiler/analyzer policy is tier 4. The path-only classifier cannot distinguish edits inside one file: register a mixed file at its highest applicable tier, accepting conservative results. Do not assign every `CMakeLists.txt` tier 4 merely because it is a build file; use existing dedicated configuration paths where available.

## The classifier

`tools/classify_change.py`:

```python
#!/usr/bin/env python3
"""Print the tier of the current change. Usage: classify_change.py [base-ref]"""
import fnmatch, pathlib, subprocess, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
CFG = pathlib.Path("tools/tiers.txt")

rules = []
module_roots = []
for line in CFG.read_text().splitlines():
    line = line.split("#", 1)[0].strip()
    if not line:
        continue
    kind, _, value = line.partition(" ")
    value = value.strip().rstrip("/")
    if kind == "module-root":
        module_roots.append(value)
    else:
        rules.append((kind, value))


def run(*args: str) -> list[str]:
    return subprocess.run(
        list(args), capture_output=True, text=True, check=True
    ).stdout.splitlines()


changed_status = run("git", "diff", "--name-status", BASE)
untracked = run("git", "ls-files", "--others", "--exclude-standard")
changed = [line.split("\t")[-1] for line in changed_status] + untracked


def kinds(path: str) -> set[str]:
    out = set()
    for kind, glob in rules:
        if fnmatch.fnmatch(path, glob) or fnmatch.fnmatch(path, f"*/{glob}"):
            out.add(kind)
    return out


def first_level_modules(paths: list[str], root: str) -> set[str]:
    prefix = root + "/"
    out = set()
    for path in paths:
        if path.startswith(prefix):
            rest = path[len(prefix):]
            if "/" in rest:
                out.add(rest.split("/", 1)[0])
    return out


# Compare architectural module sets at BASE and in the current worktree/index.
structure_events = []
base_files = run("git", "ls-tree", "-r", "--name-only", BASE)
current_files = [
    path for path in run("git", "ls-files", "--cached", "--others", "--exclude-standard")
    if pathlib.Path(path).exists()
]
for root in module_roots:
    before = first_level_modules(base_files, root)
    after = first_level_modules(current_files, root)
    for name in sorted(after - before):
        structure_events.append(f"new module: {root}/{name}")
    for name in sorted(before - after):
        structure_events.append(f"deleted module: {root}/{name}")

hits = {"structure": [], "contract": [], "test": [], "internal": []}
for path in sorted(set(changed)):
    for kind in kinds(path) or {"internal"}:
        hits.setdefault(kind, []).append(path)

if not changed and not structure_events:
    print("tier 0 — nothing changed")
    sys.exit(0)

if structure_events or hits["structure"]:
    print("tier 4 — STRUCTURE. Run Skeleton before continuing, then return to Metabolism.")
    for event in structure_events:
        print(f"  {event}")
    for path in hits["structure"]:
        print(f"  architecture policy: {path}")
    sys.exit(4)

for kind, tier, verdict in [
    ("contract", 3, "STOP. A public/deployment contract changed. Name the callers and impact; seek a human decision if the break was not already authorized."),
    ("test",     2, "Tests changed. They land in their own commit, before the implementation."),
]:
    if hits[kind]:
        print(f"tier {tier} — {verdict}")
        for p in hits[kind]:
            print(f"  {p}")
        sys.exit(tier)

print(f"tier 1 — internal only ({len(hits['internal'])} file(s)). Existing tests are the gate.")
sys.exit(0)
```

The exit code is the tier for 2, 3 and 4, and `0` for tier 1 — so a non-zero exit means exactly "this needs more than just doing it": `python3 tools/classify_change.py || echo "not a tier-1 change"`.

Run it **twice** — once against the plan, once against the finished diff. The second run is the one that catches the change that grew.

## What each tier actually requires

**Tier 1 · internal.** No process. Make the change, run the existing gates. The absence of ceremony is the point: a tier system whose cheapest lane still costs a document will be bypassed for small changes, and small changes are most changes.

**Tier 2 · behavior.** The rule is ordering, not approval. Change the tests first, in their own commit, and watch them fail for the reason you expect. Then implement. This is the whole of TDD that matters here, and it exists for a mechanical reason rather than a philosophical one: when the test and the implementation move in one commit, nothing distinguishes "I changed the expected behavior" from "I made the assertion match whatever the code now does," including for the agent writing it.

**Tier 3 · contract.** Stop and produce three things before touching anything: the list of call sites (`rg` or available symbol-reference tools, not memory), what breaks for each, and whether the change is additive or breaking. Additive changes to a surface with a handful of internal callers are usually fine to proceed on after saying so. For breaking changes, seek a human decision if the task has not already authorized the break. Adding one function to a public surface **is** a tier-3 change; the size of the addition is not the issue, the permanence of the promise is.

**Tier 4 · structure.** Re-enter Skeleton before implementing the structural part. This includes a new/deleted module, moved capability ownership, or an edit to dependency policy/direction or compiler/analyzer check policy. After Skeleton establishes the boundary and its executable check, return to Metabolism for the implementation. Repository age is irrelevant; mature repositories can hit tier 4 repeatedly.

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
| Editing the Soul block in `SPEC.md` | — | Not a tier: the user owns it. Agents propose amendments; see `soul.md` |

## When the tier rises mid-task

The correct move is to stop, not to finish and disclose. Concretely: keep the tier-1 part if it stands alone and is worth landing, revert the rest, and report — "this needs a change to `modules/export`'s public surface because X; here are the callers; do you want it?"

The reason to be strict about this is that "I was already almost done" is the argument that eventually consumes every boundary in the repository. It is also always true, which is what makes it useless as a criterion.
