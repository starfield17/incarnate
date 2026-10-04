---
name: framework
description: "Route software work through Producer, Gadfly, Surveyor, and Steward. Use for uncertain project intent, doubtful solution paths, plan stress-testing or 'grill me' requests, repository boundary or static-check policy changes, and meaningful changes to maintained code. Propose a concrete plan first; deepen consequential intent and solution decisions before implementation. Skip code-reading questions and trivial one-off work."
---

# Framework

Use one entry point for the life of a project. Choose the next mode from the work in front of you; do not run all four as a checklist. Read only the guide needed for that mode and its relevant supporting files.

## Route

1. **Goal unclear for a new project?** Read [Producer](references/producer/guide.md). It either recommends an existing solution, defines a small spike, or writes a short `SPEC.md`. Re-enter for a user-opened goal or scope change, or when new evidence exposes a consequential intent decision; do not silently change settled goals.
2. **Solution path in doubt?** Read [Gadfly](references/gadfly/guide.md) before committing to the path. An adopted Frame supplies an invariant and an oracle. Gadfly may also re-enter after implementation gets stuck or repeated friction points to the approach.
3. **Ownership, dependency shape, or static-check policy changing?** Read [Surveyor](references/surveyor/guide.md) before the structural part. It establishes the repository map, executable boundaries, and applicable contract/check policy, then hands implementation to Steward. Ordinary behavior inside an existing owner does not need this stage.
4. **Changing maintained code within a settled shape?** Read [Steward](references/steward/guide.md). It classifies the change, protects verification, and checks observable behavior. Small throwaway work and read-only questions can skip this stage.

When more than one condition holds, resolve the goal first, then the solution path, then structural boundaries, then implementation. This is resolution priority, not a mandatory pipeline. Settled intent and a settled path can go directly to Surveyor or Steward. A stage that does not apply produces no artifact.

### Routing examples

| Request / evidence | Route | Concrete first result |
|---|---|---|
| "Build a dashboard", with audience and completion behavior unclear | Producer | Propose a small completion scenario and assumptions; deepen only consequential open choices |
| The selected processing approach fails two distinct real constraints | Gadfly | Name the failing default and test a Frame invariant/oracle before another implementation attempt |
| A second existing backend requires moving ownership or dependency policy | Surveyor → Steward | Declare the changed boundary/check, then implement within it |
| A quoting bug inside the existing CSV owner | Steward | Locate row writer and quoting test; expand only for relevant helpers/state |
| A crash trace enters another module | Steward diagnosis | Inspect the implicated dependency; enter Surveyor only if fixing it needs a structural change or exposes repeated boundary leakage |

Examples anchor routing decisions; do not turn them into a required pipeline.

## Proposal-first design dialogue

Read [Design Dialogue](references/design-dialogue.md) when consequential decisions remain unresolved or the user asks to be grilled or to stress-test a plan. It is shared by the active modes, not a fifth stage.

- Start with a concrete recommended plan, let the user comment or modify it, then update affected decisions and their dependents. Investigate retrievable facts yourself.
- In Producer and Gadfly, deepen automatically when important goal or path decisions remain open. Question-round defaults are convergence reminders; stop when the key choices are settled and remaining unknowns have explicit assumptions or experiments.
- In Surveyor and Steward, consume the settled decisions and keep any new discussion narrow. Choose cheap, reversible implementation details yourself. Reopen intent or the path only for a specific change or new evidence.
- Preserve existing authorization; design dialogue adds no approval gate to work already authorized.

## Re-entry and handoffs

- Producer enters Gadfly when a clear-enough goal needs a viable path. Gadfly returns to Producer when path analysis exposes a goal, scope, priority, or acceptable-cost decision. Each switch names a concrete blocker and returns the resolved choice and its reason; do not restart the whole flow.
- A Gadfly invariant about code location or dependencies goes into Surveyor's boundary check. Other invariants and the oracle become part of Steward's verification.
- A Steward change that creates, removes, splits, or merges modules, moves capability ownership, or changes dependency or static-check policy enters Surveyor before that structural work and returns to Steward afterward.
- Repeated friction in the same module goes to Surveyor. Repeated friction with the same constraint that neither a rule change nor a code change resolves goes to Gadfly. A product intent or scope change, including a trade-off exposed by Gadfly, goes to Producer without reopening unrelated decisions.
- Preserve the existing artifacts: `SPEC.md` for intent, `AGENTS.md` and a failing boundary command for structure, a Frame invariant and check for a contested path, and `FRICTION.md` only for friction actually encountered. Do not create an artifact for a skipped stage.

## Task-local context

Surveyor establishes owners, entry points, contracts, and executable boundaries. Steward reads a task-sized portion of that structure, expanding for concrete unresolved questions. Do not preload an entire module or every direct dependency. Cross-module diagnosis is permitted; persistent internal coupling is a structural signal.

Read [Context navigation](references/context-navigation.md) when locating a change or deciding whether to expand; it includes local fixes, contract changes, dependency failures, dynamic plugins, and handoff examples. Read [Directed graph map](references/surveyor/graph-map.md) when adding graph navigation: typed/directional edges, declared versus observed dependencies, query output, freshness, and fallback. Examples are adaptable references, not mandated filenames, commands, or new artifacts.

Read [Check policy](references/surveyor/check-policy.md) when establishing or changing static checks, public contracts, or diagnostic exceptions; use the language reference linked from Surveyor for concrete settings.
