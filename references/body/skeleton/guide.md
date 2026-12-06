# Skeleton

## Contents

- [Step 0 — Decide whether to run at all](#step-0--decide-whether-to-run-at-all)
- [Architecture-transition triggers](#architecture-transition-triggers)
- [Consume settled intent and path](#consume-settled-intent-and-path)
- [The one rule that governs everything else](#the-one-rule-that-governs-everything-else)
- [Where boundaries go](#where-boundaries-go)
- [Make the local path discoverable](#make-the-local-path-discoverable)
- [Concept boundaries](#concept-boundaries)
- [How much structure](#how-much-structure)
- [The artifact](#the-artifact)
- [Enforcement](#enforcement)
- [Existing repositories](#existing-repositories)
- [Self-check before you finish](#self-check-before-you-finish)

The failure this prevents: an agent is asked to add one field to the export format. It reads forty files, edits nine, breaks two tests in a module it never opened, and adds a date helper to `utils/` that duplicates one already sitting in `common/`.

None of that is a reasoning failure. The repository made the wrong change easy to make and the right one hard to find. Skeleton changes the repository, not the agent.

## Step 0 — Decide whether to run at all

Skip it, say nothing about it, and just do the work when:

- The project is under roughly ten source files and needs no ownership work. A requested check-policy setup can still run without adding directories.
- The user asked for a specific feature or fix **and it fits the existing boundaries and check policy**. Ordinary implementation belongs to Metabolism; boundary work is not a prerequisite for typing.
- The goal or scope is still unsettled — the question is what to build. That is [Will](../../spirit/will/guide.md).
- Boundaries and the applicable check policy already exist and are enforced, and the complaint is about something else.

Run it when a change that should be local isn't, or when the change itself alters the structure that future work will inherit. Mature repositories re-enter Skeleton whenever architecture transitions; they do not graduate from it permanently.

A settled spec can enter Skeleton before any code exists. Establish only the owners, boundaries and checks the first build needs; an empty repository is not an unresolved goal.

## Architecture-transition triggers

A feature can be ordinary work and still contain a structural event. Run Skeleton **before implementing the structural part** when any of these is true:

- a module is created, deleted, split, or merged;
- responsibility for a capability moves from one module to another;
- an allowed dependency edge or dependency direction must change;
- compiler/type-checker strictness, analyzer severity, checked scope, or exception policy is being established or changed;
- a new `shared/`, `common/`, `utils/`, service registry, plugin layer, or cross-cutting abstraction is proposed because two modules need the same thing;
- the same module appears repeatedly in `FRICTION.md`, especially for different constraints;
- an ordinary change requires coupling to a neighbor's internals, or repeated undocumented internal knowledge; reading those internals to diagnose a specific failure alone is not a trigger.

Do **not** run Skeleton merely because a feature is new. A new behavior inside an existing owner is Metabolism; a new lifecycle, data model or interface shape inside an existing owner is Organ. The trigger is a change to ownership, dependency shape, or check policy, not novelty.

The normal lifecycle is therefore not `Skeleton → Metabolism` once. It is:

```text
Skeleton → Metabolism → Metabolism → Skeleton → Metabolism → ...
             local work       architecture transition
```

Discernment can enter at any point in that line. It runs when the solution path — not the boundaries — is what is in question. It hands back a frame invariant. If that invariant is about where code may live ("every formula is emitted from `ir/`"), it is a boundary rule, and it gets enforced here like any other: in the dependency policy, by the one command, after watching it fail once. The check config carries the invariant's ID (`# F1`) so that it can be traced back and retired with it.

**Budget: at most one new level of structure and one public check command.** Reuse the existing check entry point to compose necessary tools; do not create a separate workflow for every diagnostic. If the plan involves moving most of the files, it is the wrong plan — read `retrofit.md`.

## Consume settled intent and path

Use the existing completion scenario, non-goals, decision reasons, and any Frame invariant as inputs. Make cheap, reversible structural details within those constraints yourself; do not repeat Will's intent discussion.

When a new boundary choice exposes a consequential trade-off, use [Design Dialogue](../../design-dialogue.md) narrowly: propose the boundary and its cost for comment. Return to Will for a newly exposed goal/scope decision or to Discernment when evidence calls the solution path into question. Carry the concrete blocker and preserve unrelated decisions. Once resolved, return here for the executable boundary work.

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
- a public surface — one file or package that names everything exported and discloses caller semantics without requiring a read of its internals;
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
| **L0** | flat `src/` + `tests/` | One file does two jobs that change on different schedules |
| **L1** | `modules/` by capability, public surface each | Two capabilities with different dependencies or lifecycles |
| **L2** | ports at the edges | A second implementation exists now, or the dependency is external, unstable, or hard to test |
| **L3** | domain model inside one module | Real invariants, state transitions, policies — not CRUD |
| **L4** | separate deployables | Independent release, scaling, or security boundary is actually required |

Never skip a level in anticipation. Moving up late costs one refactor; moving up early costs a tax on every change forever, and the refactor anyway when the guess turns out wrong.

L3 and L4 apply to *one module at a time*. Skeleton decides that a module has earned a domain model; what that model's states, values and transitions look like is [Organ](../organ/guide.md)'s work.

## The artifact

Update these existing artifacts; create only what the task needs:

1. **Root `AGENTS.md`** — the owner/entry map and actual commands. Facts only, one screen. Template in [templates/ROOT_AGENTS.md](templates/ROOT_AGENTS.md).
2. **Module `AGENTS.md`** — only for modules a newcomer would get wrong. Template in [templates/MODULE_AGENTS.md](templates/MODULE_AGENTS.md).
3. **One command** that fails on a boundary violation.
4. **The dependency and check policy**, in machine-readable config. Put strictness, checked scope, and narrow exceptions there; [Check policy](check-policy.md) defines the handoff.

Put a local fact where its readers need it. A constraint shared by file pattern rather than module may use a host-supported path rule ([template](templates/PATH_RULE.md)); otherwise name the applicable instruction file in the map. Verify how the target host discovers these files. A directory name or frontmatter block does not itself establish that a rule was loaded.

Order both instruction files by **reread frequency**, not by narrative. Commands and hard rules at the top — they get read every session. Rationale and history at the bottom, or nowhere.

**Definition of done:** use a disposable fixture or save and restore only your probe edits. For a boundary change, introduce a forbidden import, observe the named failure, then confirm an allowed import passes. For other check-policy work, probe what changed: a type/async error for that diagnostic policy, an increased debt count for a count gate. The intended violation must fail and a valid case must pass. Never use whole-file checkout to remove a probe from a file with user changes. A check that has never failed is not known to work — a misconfigured path glob silently passes everything, and that is the most common outcome of adding architecture tests.

## Enforcement

Prose enforces nothing. Pick the cheapest mechanism that fails the build:

1. **The language.** Go's `internal/`, Rust's crate graph and `pub(crate)`, package-private visibility. Compiler-enforced under the configured build; manifest, visibility, and feature changes remain reviewable policy changes.
2. **Build or lint config.** import-linter, dependency-cruiser, depguard.
3. **A test that inspects the source.** When nothing above fits.
4. Prose. Not an option.

A frame invariant from Discernment is enforced the same way: if it can be expressed as a forbidden import or a forbidden location, it belongs in the existing boundary check.

Prefer 1 over 2 harder than feels natural. A large share of the boundaries people reach for architecture tests to protect could just be a directory the language already refuses to let you cross.

Working configurations, one file per language — read only the one you need:

- [enforcement/python.md](enforcement/python.md) — import-linter, strict typing, Ruff
- [enforcement/typescript.md](enforcement/typescript.md) — dependency-cruiser, package exports, strict typing and typed lint
- [enforcement/csharp.md](enforcement/csharp.md) — assembly visibility, nullable analysis, build analyzers
- [enforcement/c.md](enforcement/c.md) — opaque types, translation-unit linkage, target-scoped headers, compiler/analyzer checks
- [enforcement/cpp.md](enforcement/cpp.md) — modern standard/deps/presets, access control, target-scoped headers, variant/RAII/concurrency contracts, compiler/analyzer checks
- [enforcement/go.md](enforcement/go.md) — `internal/`, depguard
- [enforcement/rust.md](enforcement/rust.md) — workspace crates
- [enforcement/fallback.md](enforcement/fallback.md) — import-walking test via [scripts/check_boundaries.py](../../../scripts/check_boundaries.py) for anything else

## Existing repositories

Do not rewrite. Read [retrofit.md](retrofit.md). Declare the boundary you want, record existing violations by stable identity, and fail on any **new violation**, even when an old one was fixed.

## Self-check before you finish

- Did I write anything that would be equally true in someone else's repository? Delete it.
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
