---
paths:
  - "<glob-pattern, e.g. src/api/**/*.ts or migrations/**>"
---

# <Topic / Slice Rule>

- <repo-specific invariant or verification requirement that applies only to matching paths> — check: `<command or test path>`
- <non-obvious contract, schema, or safety constraint for these files>

---

Use this template only where the target host supports path-scoped rules.
A rule belongs here when its scope crosses modules by file pattern, such as
migrations or API schemas. Verify the host's discovery behavior; otherwise put
the fact in the applicable module instructions and link it from the root map.
Repo-wide policy belongs in root instructions, not in a pattern rule with its
scope removed.
