---
paths:
  - "<glob-pattern, e.g. src/api/**/*.ts or migrations/**>"
---

# <Topic / Slice Rule>

- <repo-specific invariant or verification requirement that applies only to matching paths> — check: `<command or test path>`
- <non-obvious contract, schema, or safety constraint for these files>

---

Create a path-scoped rule (`.claude/rules/<topic>.md`) only when a constraint
crosses modules by file pattern (such as migrations, API schemas, or test
conventions) and should load on demand rather than occupying root `AGENTS.md`
in every session. Omit the `paths` frontmatter only if the rule must survive
context compaction unconditionally; in that case it belongs in root `AGENTS.md`.
