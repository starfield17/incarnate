# <module>

<one line: the capability this module owns>

## Verify

```text
<focused test command>
<required aggregate check or module check plus final aggregate check>
```

## Entry and public contract

- Entry: <task entry path or symbol a newcomer would not find>
- Public contract: <export/type/schema path; use code for names and signatures>
- Relevant tests: <non-obvious path, otherwise omit>

State the actual visibility/import enforcement. Public exports are defined by
code, not by a second manually maintained list of names.

## Dependencies

- Allowed: <module/package; link actual policy config>
- Forbidden: <repository-specific edge and enforcing check, if non-obvious>

## Behavior not evident from types

- <caller-visible invariant or failure/state semantics, with source/test path>
- <external input validator/schema and validation owner>
- <necessary diagnostic exception and alternative check, only if present>

## Extension points, only if present

- <port/plugin contract, implementation/registration location, verification>
- <dynamic/config-driven relationships absent from static navigation>

---

Create this file only when a competent newcomer would otherwise get the module
wrong. Omit irrelevant sections and duplicate explanations already in contracts.

Example behavior fact:

`save` rejects duplicate IDs; a successful result means the write is committed.
See `store.ts:save` and `store.test.ts:duplicate-id/commit`. Use the semantics
actually guaranteed here; do not copy this promise without implementation and
behavioral evidence.
