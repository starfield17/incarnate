---
name: incarnate
description: "Carry a software project from soul to body: what it is and must never become (Soul), what to build and by which path (Will, Discernment), where code lives, what shape its parts take, and how it changes safely (Skeleton, Organ, Metabolism). Enforces progressive disclosure across both the skill and the target repository's instructions and code. Use for unclear project intent, doubtful solution paths, plan stress-testing or 'grill me' requests, state machines, data models and interface design, repository boundary or static-check policy changes, and meaningful changes to maintained code. Propose a concrete plan first. Skip code-reading questions and trivial one-off work."
---

# Incarnate

One entry point for the life of a project. A project has three layers that must stay one thing: a **soul** (what it is for, what it must never become), a **spirit** (the decisions that turn that into a buildable plan), and a **body** (code, structure, and checks). Work descends from soul to body; evidence climbs back up. Read [Soul](references/soul.md) once per project, and whenever a change touches what the project is.

Choose the mode from the work in front of you; do not run them as a checklist. **Disclose progressively: read only the guide that mode needs, and execute bundled scripts directly rather than loading their source into context.** A mode that does not apply produces no artifact.

## Route by layer (gate before loading)

Check the skip gates below **before** reading a mode's guide. When several modes apply, resolve the higher layer first: goal, then path, then skeleton, then organ, then change. Settled intent and path go straight to the body.

**Soul - what it is.** Owned by the user; lives as `## Soul` at the top of `SPEC.md`. Agents draft it during Will and propose amendments with evidence; they never infer one. See [Soul](references/soul.md).

**Spirit - what to build, by which path.**

1. **Goal unclear, or scope changing?** Read [Will](references/spirit/will/guide.md) - recommends an existing solution, defines a spike, or writes a short `SPEC.md` ([template](assets/SPEC_TEMPLATE.md)) with its Soul block.
   - *Skip without loading Will when:* the task costs less to build than to discuss (a shell one-liner or 20-line script), the user supplied a complete spec with no intent gaps, or the work is an ordinary change inside settled scope.
2. **Solution path in doubt?** Read [Discernment](references/spirit/discernment/guide.md) - makes the default path compete before commitment and pins the winner as an invariant and an oracle.
   - *Skip without loading Discernment when:* a standard solution fits cleanly, redoing the work is cheap (T1), or the user fixed the approach and wants execution rather than examination.
   - *Sub-guide:* Read [Drills](references/spirit/discernment/drills.md) only at steps 3-4 of Discernment when breaking load-bearing assumptions or stress-testing an analogy.

**Body - where, what shape, how it changes.**

3. **Ownership, dependency shape, or static-check policy changing?** Read [Skeleton](references/body/skeleton/guide.md) - repository map, on-demand instruction hierarchy, executable boundaries, and check policy.
   - *Skip without loading Skeleton when:* the repo has under ~10 source files and needs no ownership split, or the feature/fix fits existing boundaries and check policy.
   - *Sub-guides (load only what the task triggers):*
     - [Check Policy](references/body/skeleton/check-policy.md) - establishing or changing static checks, public contracts, or diagnostic exceptions.
     - [Graph Map](references/body/skeleton/graph-map.md) - adding module dependency overviews or task-scoped graph queries.
     - [Retrofit](references/body/skeleton/retrofit.md) - incremental boundary adoption and ratcheting on an existing repository. Runs [scripts/cochange.py](scripts/cochange.py).
     - Templates: [ROOT_AGENTS.md](references/body/skeleton/templates/ROOT_AGENTS.md), [MODULE_AGENTS.md](references/body/skeleton/templates/MODULE_AGENTS.md), and [PATH_RULE.md](references/body/skeleton/templates/PATH_RULE.md).
     - Language enforcement (read **only** the target language): [Python](references/body/skeleton/enforcement/python.md), [TypeScript](references/body/skeleton/enforcement/typescript.md), [Go](references/body/skeleton/enforcement/go.md), [Rust](references/body/skeleton/enforcement/rust.md), [C](references/body/skeleton/enforcement/c.md), [C++](references/body/skeleton/enforcement/cpp.md), [C#](references/body/skeleton/enforcement/csharp.md), or [Fallback](references/body/skeleton/enforcement/fallback.md) (runs [scripts/check_boundaries.py](scripts/check_boundaries.py) with [boundaries.yaml](assets/boundaries.yaml)).
4. **A part needs a shape?** Read [Organ](references/body/organ/guide.md) - state machines, data models, trust boundaries, failure/retry semantics, and top-down contract disclosure inside one owner.
   - *Skip without loading Organ when:* the task is T1, a straight-line script with no lifecycle, a pure function with precise types, or an edit inside an existing model that already holds its invariants.
   - *Sub-guide:* Read [Organ Moves](references/body/organ/moves.md) only when applying moves 1-7, writing an enumerating state-space test, or looking up language-specific idioms.
5. **Changing maintained code within a settled shape?** Read [Metabolism](references/body/metabolism/guide.md) - classifies the change, protects verification, removes what is dead, and checks observable behavior.
   - *Skip without loading Metabolism when:* there is no test or check gate yet (write one test first), the repo is a throwaway scratchpad, the user is only asking a question, or the edit touches a single unreferenced script.
   - *Sub-guides & executable scripts (load/run only on demand):*
     - [Tiers](references/body/metabolism/tiers.md) - setting up [tiers.txt](assets/tiers.txt) or resolving ambiguous diff classifications. Run [scripts/classify_change.py](scripts/classify_change.py) directly via bash.
     - [Verification Integrity](references/body/metabolism/verification.md) - preventing test weakening, running fresh-context review, or writing a stuck report. Run [scripts/check_tests_intact.py](scripts/check_tests_intact.py) directly via bash.
     - [Friction](references/body/metabolism/friction.md) - logging a rule that failed in practice or triaging ~10 accumulated entries in `FRICTION.md`.
     - [Entropy](references/body/metabolism/entropy.md) - running a dedicated dead-code or rule-retirement sweep.
     - [Ratchets](references/body/metabolism/ratchets.md) - monotonic baseline gates for non-zero legacy counts. Run [scripts/ratchet.sh](scripts/ratchet.sh) directly via bash.

### Routing examples

| Request / evidence | Route | Concrete first result |
|---|---|---|
| "Build a dashboard", audience and completion unclear | Will | Propose a completion scenario, a Soul draft, and assumptions |
| The selected processing approach fails two distinct real constraints | Discernment | Name the failing default; test a Frame invariant/oracle before another attempt |
| A second backend requires moving ownership or dependency policy | Skeleton -> Metabolism | Declare the boundary and its failing check, then implement within it |
| Add order checkout with payment retries | Organ -> Metabolism | State table, failure/idempotency semantics, enumerating test; then implement |
| Third bug fix adding a branch on `isDone`/`error` in callers | Metabolism -> Organ | Find the hidden state machine instead of a fourth branch |
| A quoting bug inside the existing CSV owner | Metabolism | Locate row writer and quoting test; expand only as needed |
| "Add sharing" to a project whose Status is `done` | Will | Check against `Is` / `Is not` before any design |

## Proposal-first design dialogue

Read [Design Dialogue](references/design-dialogue.md) when consequential decisions remain open or the user asks to be grilled. It is shared by all modes.

- Start with a concrete recommended plan; let the user comment; update affected decisions and their descendants. Investigate retrievable facts yourself.
- In Will and Discernment, deepen automatically while important goal or path decisions remain open. Stop when the key choices are settled and the rest are explicit assumptions or experiments.
- In Skeleton, Organ, and Metabolism, consume settled decisions and keep new discussion narrow. Choose cheap, reversible details yourself.
- Preserve existing authorization; design dialogue adds no approval gate to authorized work.

## Progressive disclosure in the repository

Apply the same staged loading discipline to every document and source file written in the repository:

- **Instruction hierarchy:** Keep root `AGENTS.md` / `CLAUDE.md` under one screen (always loaded, survives compaction). Push module-local contracts into subdirectory `AGENTS.md` (loaded on directory touch) and cross-cutting file-type rules into `.claude/rules/<topic>.md` with `paths:` globs (loaded on file match).
- **Spec hot/cold split:** Keep `Soul`, `Spirit`, `Do not build`, and active `F#` checks at the top of `SPEC.md`. Fold resolved Frame argumentation and offload long historical logs so session startup stays light.
- **Code top-down disclosure:** Make public surface files (`index.ts`, `public.py`, `.h`) self-contained so callers never read `internal/` to learn failure or retry semantics. Inside source files, put exported types, state tables, and entry signatures at the top, and private helpers below.
- **Task-local reading:** Read [Context Navigation](references/context-navigation.md) when locating a change or deciding whether to expand. Search before loading; expand one hop at a time for a named unresolved question.

## The links between layers

- **Incarnation (down).** Soul tenets `S` -> decisions `D` and prohibitions `N` -> checks that cite them (`# N2 <- S2`). Every `N` and Frame invariant `F` names a `check:` or a `review:`. Details in [Soul](references/soul.md#lineage--the-convention-that-binds-the-layers).
- **Witness (up).** `FRICTION.md` (a rule was wrong), `Found · Not doing` (out-of-scope problems), `Witnessed:` (Done-when observed in the real delivery form), user reports. Fix at the lowest layer that can hold the fix; climb only with the evidence the escalation ladder in Soul asks for.
- **Discernment (across).** Tests whether a tenet decides anything, whether a path moves the difficulty, whether a check measures the spirit or only the letter.

## Re-entry and handoffs

- Will enters Discernment when a clear-enough goal needs a viable path; Discernment returns to Will when path analysis exposes a goal, scope, priority, or acceptable-cost decision. Each switch names a concrete blocker and returns the resolved choice; do not restart.
- A Frame invariant about code location goes to Skeleton's boundary check; one about the shape of state or data goes to Organ; the rest and the oracle become Metabolism's verification.
- A Metabolism change that creates, removes, splits, or merges modules, moves ownership, or changes dependency or check policy enters Skeleton first. A change whose natural fix is another special-case branch, correlated field, or mode flag enters Organ first. Both return to Metabolism.
- Repeated friction in one module -> Skeleton. Repeated friction with one constraint that neither rule nor code can defend -> Discernment. Intent or scope change -> Will. Pressure against a Soul tenet -> a proposed amendment to the user.
- A project whose Status is `done` accepts fixes, upkeep, and deletions; new capability goes through Will.
