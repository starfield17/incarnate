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

List actual enforced policy; do not paste generic design advice. Explain a
necessary judgment-only limitation as such, with its observation/review owner.

## Map

| Directory | Owns | Entry / contract | Depends on |
|---|---|---|---|
| `modules/<a>` | <capability> | <entry path; contract path> | <permitted dependency> |
| `modules/<b>` | <capability> | <entry path; contract path> | <permitted dependency> |

Read applicable module instructions (`modules/<name>/AGENTS.md`) and path-scoped
rules (`.claude/rules/<topic>.md`) on demand when working in those paths. Omit
module files when ordinary code and this map already answer the necessary
questions. Do not list every source file.

## Navigation facts, only if needed

- <non-obvious test location or generated source and regeneration command>
- <existing definition/reference/graph query entry and freshness limitations>
- <allowed-edge config location; observed graph is navigation evidence>
- <narrow existing exception and its alternative check>

---

Keep the filled file to one screen (<200 lines) — it loads into every session
and is re-injected after context compaction. Push module-local facts into
subdirectory `AGENTS.md` and file-pattern rules into `.claude/rules/*.md` with
`paths:` frontmatter so they load only on demand. Use `<!-- ... -->` comments
for human-only maintainer notes that should not consume agent context.

Example map row (adapt paths; not a required layout):

| Directory | Owns | Entry / contract | Depends on |
|---|---|---|---|
| `src/export` | CSV/JSON serialization | `index.ts` / `schema.ts` | `records` public API |
