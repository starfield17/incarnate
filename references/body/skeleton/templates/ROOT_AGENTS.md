# <repository>

<one line: what this repository is>

## Commands

```text
<install>
<focused test command, with how to choose the target>
<aggregate check>         # exact blocking entry point used in CI
```

## Enforced policy

- <repo-specific boundary rule> — <actual checker/config path>
- <checked source/tests; strictness and exception config paths>
- <measurement files whose changes require separate review under Metabolism>
- (T3/T4 or shared repos) Tracked files stay host-agnostic: keep developer home paths, local toolchains, and hostnames in env/`PATH` rather than committed files; resolve external paths by override → discovery → clear error; use synthetic fixtures in tests — <host-leak check in aggregate check command>

List actual enforced policy; do not paste generic design advice. Explain a
necessary judgment-only limitation as such, with its observation/review owner.

## Map

| Directory | Owns | Entry / contract | Depends on |
|---|---|---|---|
| `modules/<a>` | <capability> | <entry path; contract path> | <permitted dependency> |
| `modules/<b>` | <capability> | <entry path; contract path> | <permitted dependency> |

Read applicable module instructions. Omit module files when ordinary code and
this map already answer the necessary questions. If the repository uses path-scoped rules, name their location and applicable paths. Do not list every source file.

## Navigation facts, only if needed

- <non-obvious test location or generated source and regeneration command>
- <existing definition/reference/graph query entry and freshness limitations>
- <allowed-edge config location; observed graph is navigation evidence>
- <narrow existing exception and its alternative check>

---

Keep the filled file to one screen. Replace placeholders with actual facts;
omit irrelevant sections. Do not add a graph tool solely to fill a field.

Example map row (adapt paths; not a required layout):

| Directory | Owns | Entry / contract | Depends on |
|---|---|---|---|
| `src/export` | CSV/JSON serialization | `index.ts` / `schema.ts` | `records` public API |
