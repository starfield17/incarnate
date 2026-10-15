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
| Skeleton | Establish ownership, boundaries, on-demand instruction hierarchy, and check policy |
| Organ | Shape state, data, and self-disclosing interfaces |
| Metabolism | Change maintained code without weakening verification |

## Design philosophy

Correct code can still build the wrong project. Incarnate connects the project's identity, its decisions, and its implementation so that local changes stay accountable to what the project is for. Intent descends into contracts and checks; evidence from implementation and real use feeds back into decisions.

- **Propose, then listen.** Begin with a concrete recommendation that the user can question and refine. Keep consequential choices visible; resolve routine details within the agreed scope.
- **Make principles observable.** An adopted constraint needs a failing check or an explicit review criterion. Passing tests are evidence; completion means the intended scenario works in its actual delivery form.
- **Disclose progressively (in the skill and in the repo).** Load only the guides and code a task needs, when it needs them. In the skill, [SKILL.md](SKILL.md) links directly to every sub-guide one level deep and delegates deterministic checks to standalone executable scripts in `scripts/`. In the repository, root instructions stay under one screen, module and file-pattern rules load on demand, public contracts disclose caller semantics without exposing `internal/`, and source files order exports and state tables above private helpers.
- **Let the change pay for the process.** Use only the modes the task needs. Clear intent and settled boundaries lead directly to implementation; a small fix should stay small.
- **Give structure a reason to exist.** Add boundaries, abstractions, and states in response to concrete needs. Preserve a channel for deleting dead code, retiring rules, and deciding what not to build.
- **Keep feedback alive.** When implementation exposes a wrong assumption, revisit the lowest layer that can resolve it. An honest finding that an existing solution is enough, a path is unsuitable, or a project is finished is a useful outcome.

## Package layout

```text
incarnate/
├── SKILL.md                  # Level 2 entry router & 1-hop reference index
├── scripts/                  # Level 3 zero-token executable scripts
│   ├── classify_change.py    # Mechanical diff tier classifier (tiers 1-4)
│   ├── check_tests_intact.py # Detects test assertion drops or new skips
│   ├── check_boundaries.py   # Fallback import-boundary enforcer
│   ├── cochange.py           # Git co-change seam detector for retrofits
│   └── ratchet.sh            # Monotonic baseline gate for legacy debt
└── references/               # Level 3 on-demand guides & templates
    ├── soul.md
    ├── design-dialogue.md
    ├── context-navigation.md
    ├── spirit/
    │   ├── will/guide.md
    │   └── discernment/{guide.md, drills.md}
    └── body/
        ├── skeleton/{guide.md, check-policy.md, graph-map.md, retrofit.md, templates/, enforcement/}
        ├── organ/{guide.md, moves.md}
        └── metabolism/{guide.md, tiers.md, verification.md, friction.md, entropy.md, ratchets.md}
```

## Usage

Invoke `/incarnate` (in Claude Code) or `$incarnate` with the task you want to work on. [SKILL.md](SKILL.md) is the entry point; it routes to the relevant guides in `references/` and scripts in `scripts/`.

```text
Use /incarnate to turn this project idea into a concrete plan.
Use /incarnate to challenge the proposed implementation path.
Use /incarnate to add this feature within the existing project boundaries.
```

The skill works with the project's own artifacts: `SPEC.md` for identity and decisions, `AGENTS.md` / `CLAUDE.md` and `.claude/rules/` for progressive navigation and enforced policy, code and tests for local invariants, and `FRICTION.md` when a rule or assumption actually fails. It creates only the artifacts the work needs.
