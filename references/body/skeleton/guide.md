# Skeleton

## Contents

- [Step 0 — Fast bailout and architecture triggers](#step-0--fast-bailout-and-architecture-triggers)
- [The one rule that governs everything else](#the-one-rule-that-governs-everything-else)
- [Where boundaries go](#where-boundaries-go)
- [Make the local path discoverable](#make-the-local-path-discoverable)
- [Concept boundaries](#concept-boundaries)
- [How much structure](#how-much-structure)
- [The artifact and progressive instruction hierarchy](#the-artifact-and-progressive-instruction-hierarchy)
- [Enforcement](#enforcement)
- [Existing repositories](#existing-repositories)
- [Self-check before you finish](#self-check-before-you-finish)

The failure this prevents: an agent is asked to add one field to the export format. It reads forty files, edits nine, breaks two tests in a module it never opened, and adds a date helper to `utils/` that duplicates one already sitting in `common/`.

None of that is a reasoning failure. The repository made the wrong change easy to make and the right one hard to find. Skeleton changes the repository, not the agent.

## Step 0 — Fast bailout and architecture triggers

Skip immediately when the project is under roughly ten source files and needs no ownership split, when there is no code yet (that is [Will](../../spirit/will/guide.md)), or when the requested feature/fix fits existing boundaries and check policy (that is [Metabolism](../metabolism/guide.md)).

Run Skeleton **before implementing the structural part** when any of these holds:

- a module is created, deleted, split, or merged;
- responsibility for a capability moves from one module to another;
- an allowed dependency edge or dependency direction must change;
- compiler/type-checker strictness, analyzer severity, checked scope, or exception policy is being established or changed;
- a new `shared/`, `common/`, `utils/`, service registry, plugin layer, or cross-cutting abstraction is proposed because two modules need the same thing;
- the same module appears repeatedly in `FRICTION.md`, especially for different constraints;
- an ordinary change requires coupling to a neighbor's internals, or repeated undocumented internal knowledge; reading those internals to diagnose a specific failure alone is not a trigger.

Do **not** run Skeleton merely because a feature is new. A new behavior inside an existing owner is Metabolism; a new lifecycle, data model, or interface shape inside an existing owner is [Organ](../organ/guide.md).

```text
Skeleton → Metabolism → Metabolism → Skeleton → Metabolism → ...
             local work       architecture transition
```

Consume the existing completion scenario, non-goals, decision reasons, and any Frame invariant from [Discernment](../../spirit/discernment/guide.md). When a new boundary choice exposes a consequential trade-off, use [Design Dialogue](../../design-dialogue.md) narrowly.

**Budget: at most one new level of structure and one public check command.** Reuse the existing check entry point to compose necessary tools; do not create a separate workflow for every diagnostic. If the plan involves moving most of the files, it is the wrong plan — read [retrofit.md](retrofit.md).

## The one rule that governs everything else

Every sentence you are tempted to write into a repository instruction file is a fact, a rule, or an opinion.

| | What it is | Where it goes |
|---|---|---|
| **Fact** | True here, false elsewhere. "Auth lives in `modules/identity`." "Checks run with `make check`." | The map |
| **Rule** | Must never happen, and something breaks when it does. "`training` must not import `inference` internals." | A check. Prose only as a comment on the check |
| **Opinion** | True everywhere. "Prefer composition over inheritance." "Don't over-abstract." | Nowhere. Delete it |

Two tests help decide which one you're holding:

- **Could this be false in a different repository?** If no, it's an opinion.
- **If someone violates it, does a command fail?** If no, do not present it as an enforced rule. A repository-specific risk requiring judgment belongs in the named review/handoff with its observable evidence, not as a claim of compiler enforcement.

Deleting opinions is not tidiness. A capable model already holds them, so they carry no information — and they sit next to the facts, which the model *cannot* recover on its own, competing for the same attention. A repository manual that opens with three paragraphs of sound general advice has taught the agent that the file is skippable, and the agent is right.

## Where boundaries go

The common mistake is cutting by **kind of code** instead of by **reason to change**. `controllers/ services/ repositories/ models/` is a filing system, not a set of boundaries: nearly every feature touches all four, so the agent must load all four, and the boundary protects nothing while costing four directories of navigation.

Cut where change stops propagating. Two tests for a proposed boundary:

> **The three changes test.** Name three changes plausibly coming in the next few months. If two or more cross the boundary, it is in the wrong place.

> **The fresh-context test.** Can a fresh agent locate and verify a representative local change using applicable instructions, the task entry/implementation/tests, and the dependency contracts it actually uses? Do not require reading the entire module. If ordinary modification repeatedly needs undocumented neighbor internals or conversation history, fix the boundary or missing fact. Cross-module diagnosis may still inspect implementations.

Use git co-change history as evidence for the first test, not proof of ownership: broad commits and coordinated contract migrations also co-change. [retrofit.md](retrofit.md) uses [scripts/cochange.py](../../../scripts/cochange.py). For the second test, try one representative local task and identify unnecessary reads and their causes; do not add a token quota or mandatory reading log.

A boundary is not a folder name. It consists of:

- a directory owning one capability;
- a public surface — one file or package that names everything exported and discloses caller semantics at the top;
- an internal region nothing outside may import;
- its tests, adjacent;
- a declared list of what it may depend on.

Only the last two make it real. The first three are naming conventions until something enforces them.

## Make the local path discoverable

Map capability owners to concrete entry/contract paths and verification commands. Keep same-change implementation and tests easy to locate within an owner; a capability module can contain several task-sized slices without creating a directory for each tiny feature. Do not impose a new directory layout on a repository whose navigation already works.

Use [Context navigation](../../context-navigation.md) for the reading protocol and worked examples. Use [Directed graph map](graph-map.md) when adding a module-level dependency overview or task queries. Root instructions carry navigation facts and actual query entry points; generated symbols/edges stay in tools.

## Concept boundaries

A change can be clean at every module boundary and still be wrong because it turns the project into a different product: a local compressor becoming a cloud platform, a focused library becoming a framework. That boundary is not a module rule and does not belong in `AGENTS.md` as advice. It is the `Is not` line of the project's Soul block in `SPEC.md` (see [Soul](../../soul.md)).

Before a structural change that adds a capability, read `Is` / `Is not`. If the change moves the project toward an `Is not`, stop structural work and go to [Will](../../spirit/will/guide.md) — or, if the user is clearly asking for a different product, propose the Soul amendment. If there is no Soul block, there is no concept boundary to enforce; do not invent one.

## How much structure

You must be able to name the event that pushed you up a level. "It might grow" is not an event.

| Level | Shape | Event that justifies moving up |
|---|---|---|
| **L0** | flat `src/` + `tests/` | One file does two jobs that change on different schedules, or forces an agent to load unrelated implementation details just to read the public contract |
| **L1** | `modules/` by capability, public surface each | Two capabilities with different dependencies or lifecycles |
| **L2** | ports at the edges | A second implementation exists now, or the dependency is external, unstable, or hard to test |
| **L3** | domain model inside one module | Real invariants, state transitions, policies — not CRUD |
| **L4** | separate deployables | Independent release, scaling, or security boundary is actually required |

Never skip a level in anticipation. Moving up late costs one refactor; moving up early costs a tax on every change forever, and the refactor anyway when the guess turns out wrong.

L3 and L4 apply to *one module at a time*. Skeleton decides that a module has earned a domain model; what that model's states, values and transitions look like is [Organ](../organ/guide.md)'s work.

## The artifact and progressive instruction hierarchy

Structure repository instructions so an agent loads only the rules that apply to the files it touches:

| Tier | File | When it loads & compaction behavior | What belongs in it |
|---|---|---|---|
| **1 · Root map** | Root `AGENTS.md` / `CLAUDE.md` ([template](templates/ROOT_AGENTS.md)) | Loaded at every session start; re-injected from disk after context compaction | Commands, repo-wide enforced policy, and the module owner/entry map. One screen (<200 lines), facts only |
| **2 · Module scope** | `modules/<name>/AGENTS.md` ([template](templates/MODULE_AGENTS.md)) | Loaded on demand when reading or editing files in that subdirectory; summarized on compaction | Only for modules a newcomer would get wrong: local verify command, non-obvious entry/contract path, caller-visible invariants |
| **3 · File-pattern scope** | `.claude/rules/<topic>.md` with `paths:` YAML frontmatter ([template](templates/PATH_RULE.md)) | Loaded on demand when reading or editing files matching the `paths:` globs | Cross-cutting rules tied to specific file types (`migrations/**`, `**/*.test.ts`, `**/openapi.yaml`) that would otherwise bloat root `AGENTS.md` |

Order every instruction file by **reread frequency**, not by narrative. Commands and hard rules sit at the top; rationale and history sit at the bottom, or in block HTML comments (`<!-- maintainer note -->`), which are stripped before entering the agent's context window.

Also establish:

- **One command** that fails on a boundary violation.
- **The dependency and check policy**, in machine-readable config. Put strictness, checked scope, and narrow exceptions there; [Check policy](check-policy.md) defines the handoff.

**Definition of done:** use a disposable fixture or save and restore only your probe edits; introduce a forbidden import, run the command, observe the named failure, then confirm an allowed import passes. For a check-policy change, also prove a representative type/async error is caught and ordinary valid code passes. Never use whole-file checkout to remove a probe from a file with user changes.

## Enforcement

Prose enforces nothing. Pick the cheapest mechanism that fails the build:

1. **The language.** Go's `internal/`, Rust's crate graph and `pub(crate)`, package-private visibility.
2. **Build or lint config.** import-linter, dependency-cruiser, depguard.
3. **A test that inspects the source.** When nothing above fits.
4. Prose. Not an option.

A frame invariant from Discernment is enforced the same way: if it can be expressed as a forbidden import or a forbidden location, it belongs in the existing boundary check.

Working configurations, one file per language — read only the one you need:

- [enforcement/python.md](enforcement/python.md) — import-linter, strict typing, Ruff
- [enforcement/typescript.md](enforcement/typescript.md) — dependency-cruiser, package exports, strict typing and typed lint
- [enforcement/csharp.md](enforcement/csharp.md) — assembly visibility, nullable analysis, build analyzers
- [enforcement/c.md](enforcement/c.md) — opaque types, translation-unit linkage, target-scoped headers, compiler/analyzer checks
- [enforcement/cpp.md](enforcement/cpp.md) — access control, target-scoped headers, variant/RAII contracts, compiler/analyzer checks
- [enforcement/go.md](enforcement/go.md) — `internal/`, depguard
- [enforcement/rust.md](enforcement/rust.md) — workspace crates
- [enforcement/fallback.md](enforcement/fallback.md) — import-walking test via [scripts/check_boundaries.py](../../../scripts/check_boundaries.py) for anything else

## Existing repositories

Do not rewrite. Read [retrofit.md](retrofit.md). Declare the boundary you want, record existing violations by stable identity, and fail on any **new violation**, even when an old one was fixed.

## Self-check before you finish

- Did I write anything that would be equally true in someone else's repository? Delete it.
- Did I push module-specific or file-pattern rules into on-demand files (`modules/<name>/AGENTS.md` or `.claude/rules/*.md` with `paths:`) instead of bloating root `AGENTS.md`?
- Is there a rule stated in prose that no command checks? Either make it executable or label a necessary repository-specific review limitation and its owner.
- Did the check reject the intended violation and accept a valid case, without discarding existing edits?
- Do checked paths include public surfaces and relevant tests, and do CI failures block completion?
- Are diagnostic suppressions narrow, justified, and covered by an alternative observation?
- Did I add structure without being able to name the event that required it?
- Could a fresh agent locate a task entry, necessary contract/implementation/tests, and verification without preloading the whole module?
- Does every directory have an owner and a reason to change, or did a `shared/` appear because two things looked alike?
- Did a structural change move the project toward a Soul `Is not` without going through Will?
- Did I design the inside of a module (states, data shapes) here instead of leaving it to Organ?
- Is root `AGENTS.md` longer than one screen?
