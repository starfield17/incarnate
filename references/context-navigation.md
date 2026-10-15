# Task-local context navigation

Read when locating a change, choosing what to read next, or recovering from an unproductive search. Skeleton makes this navigation possible; Metabolism uses it. The examples specify the decision pattern, not required filenames or tools.

## Locate, read, expand, stop

1. Read applicable repository instructions, including parent instructions required by the environment. Use the root map to locate an owner, entry point, public contract, and verification command. If no map exists, search paths and task terms; do not create a map as a prerequisite to a small fix.
2. Search before loading. Prefer `rg --files`, then scoped `rg -n`, or available definition/reference tools. Start with paths or symbols; open the relevant function plus the imports, state, and surrounding control flow needed to interpret it. Small coherent files may be cheaper to read whole.
3. Read the relevant contract, implementation, and tests. This is a default order, not three mandatory passes. A failing test or stack trace can be the first entry point. Do not preload all source in a module or all exports of its dependencies.
4. Expand for a named unresolved question. Follow one relevant relationship at a time: a caller, callee, input/state source, validator, registration, configuration, or test fixture. Batch independent lookups. Global path/reference discovery is allowed; global content loading is not the default.
5. Stop expanding when the behavior, likely change location, relevant invariants/consumers, and verification route are understood well enough to act. New failures or evidence reopen the investigation. Search exhaustion is not evidence of correctness.

Keep the next question in the working plan or tool intent; do not create a reading diary. Reuse information already read unless the source changed, an index is stale, or a specific detail is missing. Prefer a source path and symbol over a duplicated prose summary; summaries support navigation and never replace current code as evidence.

## Choose an expansion direction

| Work | Starting point | Direction and stopping condition |
|---|---|---|
| Diagnose a failure | Failed assertion, output, stack frame | Trace data/control sources and relevant callees until the failure is explained and can be reproduced |
| Change a public contract | Changed field, type, or exported symbol | Find callers/consumers, then follow onward where semantics propagate; stop at an unchanged validated contract or an explicitly covered consumer |
| Change local implementation | Task entry and related test | Read necessary local state/helpers; check whether the public promise stays unchanged |
| Diagnose dynamic dispatch | Registry key, config, plugin manifest | Inspect registration and selected implementation; supplement static references with runtime evidence |

This borrows the direction of program slicing; symbol/import traversal is not a sound whole-program slice. A call graph does not capture all data or control dependencies. Reflection, templates, serialized names, subprocesses, and external consumers need additional evidence.

## Diagnose across a boundary without redesigning it

Reading another module's internals to investigate a failure is permitted. Do not introduce an internal import or change ownership merely because you inspected it.

Route to Skeleton when an ordinary change requires an internal cross-module dependency, ownership/policy change, or repeated reliance on undocumented neighbor details. A public contract addition within the same owner remains Metabolism tier 3 unless dependency or ownership shape also changes. Route to Organ when the change keeps wanting another special case around a state or data shape the model does not express. Route to Discernment when the approach itself fails; do not confuse search difficulty with a failed solution path.

## Worked examples

### A. Local CSV quoting bug

**Request:** commas inside a cell are exported without quoting.

- Locate `export/csv.ts` from the map or scoped search. Read `writeCsvRow`, its input type, and the quoting tests.
- If quoting delegates to `escapeCell`, read that function. If its behavior depends on dialect settings, read the setting definition and relevant fixture.
- Stop when the faulty branch and expected output are established; change it and run the existing focused test plus required gates.
- Do not load JSON export, all storage internals, or add a formatter abstraction. A helper implementation change with no test/public files changed is tier 1; a regression-test edit makes it tier 2.

### B. Public timestamp representation changes

**Request:** replace the exported timestamp string with integer milliseconds.

- Read the timestamp schema and use definition/reference search to enumerate consumers. Treat this as tier 3 and identify authorization for the break.
- Inspect actual consumers that parse, display, or persist the value. Follow serialized field names and fixtures as well as symbol references.
- Stop at consumers whose behavior is understood and covered. Record external consumers that cannot be enumerated; do not claim a complete impact set.
- Do not read every module that merely imports an unrelated export from the same package. Do not treat an empty reference result as proof of no consumers.

### C. Failure inside a dependency

**Request:** exporting an empty dataset crashes in `records.normalize`.

- Read the failing test, export call, and `normalize` contract. Inspect `normalize` internals if the trace or reproduction points there.
- If `normalize` violates its stated empty-input behavior, fix that behavior in its existing owner under Metabolism; cross-module diagnosis alone does not trigger Skeleton.
- If export can only work by reaching into records' private cache, propose a contract seam or responsibility correction. Ownership/dependency changes enter Skeleton before implementation.

### D. Config-selected plugin

**Request:** the selected formatter is never called; static references show no callers.

- Search the formatter key in configuration and manifests, then read the registry and factory selecting its implementation.
- Reproduce the selected path or inspect existing runtime tracing. The dynamic registration is the next edge even if a static graph omitted it.
- Stop after the selected implementation and dispatch failure are established. Do not delete an apparently unused plugin based on static references.

### E. Broad search, narrow reading

**Request:** fix retry handling, owner unknown.

```bash
rg --files src tests
rg -l 'retry|backoff' src tests
rg -n 'retry|backoff' src/network tests/network
```

These are example paths and search terms: substitute the repository's equivalents. First choose candidate paths, then inspect relevant results. Search the whole repository if necessary, but avoid dumping every matching file into context. Truncated output means the query/result set needs refinement, not that unseen matches do not matter.

### F. Resume or reviewer handoff

Carry the behavior, changed paths/symbols, relevant decisions, unresolved questions, exact check results, and any index limitations in the existing task/review packet. Example:

```text
Behavior: CSV cells containing commas must be quoted.
Owner/entry: export / src/export/csv.ts:writeCsvRow
Evidence: tests/export/csv.test.ts:comma-cell; failure reproduced
Next: inspect escapeCell's quote branch; JSON export is unrelated
Verification: npm test -- tests/export/csv.test.ts; npm run check
```

Read the current source before editing. Do not copy the full exploration transcript or require another agent to reconstruct it.
