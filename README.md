# Incarnate

A skill for carrying a software project from intent to working code, and keeping that intent intact as the project changes.

The project has three layers:

- **Soul** — what it is for, what it must never become, and the trade-offs it chooses.
- **Spirit** — what to build and which path to take.
- **Body** — where code lives, how its parts are shaped, and how changes are verified.

Five modes address the work at hand:

| Mode | Purpose |
|---|---|
| Will | Clarify the goal and define completion |
| Discernment | Test competing paths before committing |
| Skeleton | Establish ownership, boundaries and check policy |
| Organ | Shape state, data and interfaces |
| Metabolism | Change maintained code without weakening verification |

## Design philosophy

Correct code can still build the wrong project. Incarnate connects the project's identity, its decisions and its implementation so that local changes stay accountable to what the project is for. Intent descends into contracts and checks; evidence from implementation and real use feeds back into decisions.

- **Propose, then listen.** Begin with a concrete recommendation that the user can question and refine. Keep consequential choices visible; resolve routine details within the agreed scope.
- **Make principles observable.** An adopted constraint needs a failing check or an explicit review criterion. Passing tests are evidence; completion means the intended scenario works in its actual delivery form.
- **Read what the change needs.** Load the relevant guide, then follow a concrete question through the repository. Contracts should let callers work without learning the internals they hide.
- **Let the change pay for the process.** Use only the modes the task needs. Clear intent and settled boundaries lead directly to implementation; a small fix should stay small.
- **Give structure a reason to exist.** Add boundaries, abstractions and states in response to concrete needs. Preserve a channel for deleting dead code, retiring rules and deciding what not to build.
- **Keep feedback alive.** When implementation exposes a wrong assumption, revisit the lowest layer that can resolve it. An honest finding that an existing solution is enough, a path is unsuitable, or a project is finished is a useful outcome.

The five modes are entry points, not a mandatory sequence. Will and Discernment settle open questions about intent and approach. Skeleton, Organ and Metabolism carry those decisions into repository structure, the shape of individual parts and safe changes. Move between them when the evidence calls for it.

## Usage

Invoke `$incarnate` with the task you want to work on. [SKILL.md](SKILL.md) is the entry point; it routes to the relevant guides in `references/`. Reusable checks live in `scripts/`; starting configurations and the spec template live in `assets/`. Run scripts from the target repository, using the interpreter and dependencies appropriate to that environment.

For example:

```text
Use $incarnate to turn this project idea into a concrete plan.
Use $incarnate to challenge the proposed implementation path.
Use $incarnate to add this feature within the existing project boundaries.
```

The skill works with the project's own artifacts: `SPEC.md` for identity and decisions, `AGENTS.md` for navigation and enforced policy, code and tests for local invariants, and `FRICTION.md` when a rule or assumption actually fails. It creates only the artifacts the work needs.

Run the helper regression tests with `python3 -m unittest discover -s tests`. They exercise the command-line gates in temporary repositories.
