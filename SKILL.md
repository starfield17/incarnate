---
name: incarnate
description: "Carry a software project from soul to body: what it is and must never become (Soul), what to build and by which path (Will, Discernment), where code lives, what shape its parts take, and how it changes safely (Skeleton, Organ, Metabolism). Use for unclear project intent, doubtful solution paths, plan stress-testing or 'grill me' requests, state machines, data models and interface design, repository boundary or static-check policy changes, maintenance sweeps, friction triage, and meaningful changes to maintained code. Propose a concrete plan first. Skip code-reading questions and trivial one-off work."
---

# Incarnate

One entry point for the life of a project. A project has three layers that must stay one thing: a **soul** (what it is for, what it must never become), a **spirit** (the decisions that turn that into a buildable plan) and a **body** (code, structure and checks). Work descends from soul to body; evidence climbs back up. Read [Soul](references/soul.md) once per project, and whenever a change touches what the project is.

Choose the mode from the work in front of you; do not run them as a checklist. Decide whether a mode applies before loading its guide. Read only the guide and sub-guides the current task needs; run bundled scripts without reading their source unless adapting or debugging them. A mode that does not apply produces no artifact.

## Route by layer

**Soul — what it is.** Owned by the user; lives as `## Soul` at the top of `SPEC.md`. Agents draft it during Will and propose amendments with evidence; they never infer one. See [Soul](references/soul.md).

**Spirit — what to build, by which path.**

1. **Goal unclear, or scope changing?** [Will](references/spirit/will/guide.md) — recommends an existing solution, defines a spike, or writes a short `SPEC.md` with its Soul block. Re-enter for a user-opened goal or scope change, or when evidence exposes a consequential intent decision.
2. **Solution path in doubt?** [Discernment](references/spirit/discernment/guide.md) — makes the default path compete before commitment and pins the winner as an invariant and an oracle. Also re-enters when implementation keeps failing for different reasons, and can test any layer's claims.

**Body — where, what shape, how it changes.**

3. **Establishing or changing ownership, dependency shape or check policy?** [Skeleton](references/body/skeleton/guide.md) — repository map, executable boundaries, check policy. Ordinary behavior inside an existing owner does not need it. A small repository may still need check-policy work without new directories.
4. **A part needs a shape?** [Organ](references/body/organ/guide.md) — state machines, data models, trust boundaries, failure and retry semantics, interfaces inside one owner. Run before implementing a new lifecycle, correlated fields, a persisted or crossing data type, a retried or concurrent operation, or when a fix wants "another `if`".
5. **Changing maintained code within a settled shape?** [Metabolism](references/body/metabolism/guide.md) — classifies the change, protects verification, removes what is dead, checks observable behavior.

For a dead-code, unused-dependency or rule-retirement sweep, start with [Entropy](references/body/metabolism/entropy.md). For triage of accumulated friction, start with [Friction](references/body/metabolism/friction.md). These are Metabolism tasks, not new modes.

Skip goal and path work when intent and approach are settled. Skip structure and model work when the change fits existing boundaries, check policy and invariants. A question or throwaway script needs none of the change machinery.

When several hold, resolve the higher layer first: goal, then path, then skeleton, then organ, then change. This is resolution priority, not a pipeline. Settled intent and path go straight to the body.

### Routing examples

| Request / evidence | Route | Concrete first result |
|---|---|---|
| "Build a dashboard", audience and completion unclear | Will | Propose a completion scenario, a Soul draft and assumptions |
| The selected processing approach fails two distinct real constraints | Discernment | Name the failing default; test a Frame invariant/oracle before another attempt |
| A second backend requires moving ownership or dependency policy | Skeleton → Metabolism | Declare the boundary and its failing check, then implement within it |
| Add order checkout with payment retries | Organ → Metabolism | State table, failure/idempotency semantics, enumerating test; then implement |
| Third bug fix adding a branch on `isDone`/`error` in callers | Metabolism → Organ | Find the hidden state machine instead of a fourth branch |
| A quoting bug inside the existing CSV owner | Metabolism | Locate row writer and quoting test; expand only as needed |
| "Add sharing" to a project whose Status is `done` | Will | Check against `Is` / `Is not` before any design |

## Proposal-first design dialogue

Read [Design Dialogue](references/design-dialogue.md) when consequential decisions remain open or the user asks to be grilled. It is shared by all modes.

- Start with a concrete recommended plan; let the user comment; update affected decisions and their descendants. Investigate retrievable facts yourself.
- In Will and Discernment, deepen automatically while important goal or path decisions remain open. Stop when the key choices are settled and the rest are explicit assumptions or experiments.
- In Skeleton, Organ and Metabolism, consume settled decisions and keep new discussion narrow. Choose cheap, reversible details yourself.
- Preserve existing authorization; design dialogue adds no approval gate to authorized work.

## The links between layers

- **Incarnation (down).** Soul tenets `S` → decisions `D` and prohibitions `N` → checks that cite them (`# N2 ← S2`). Every `N` and Frame invariant `F` names a `check:` or a `review:`. Details in [Soul](references/soul.md#lineage--the-convention-that-binds-the-layers).
- **Witness (up).** `FRICTION.md` (a rule was wrong), `Found · Not doing` (out-of-scope problems), `Witnessed:` (Done-when observed in the real delivery form), user reports. Fix at the lowest layer that can hold the fix; climb only with the evidence the escalation ladder in Soul asks for.
- **Discernment (across).** Tests whether a tenet decides anything, whether a path moves the difficulty, whether a check measures the spirit or only the letter.

## Re-entry and handoffs

- Will enters Discernment when a clear-enough goal needs a viable path; Discernment returns to Will when path analysis exposes a goal, scope, priority or acceptable-cost decision. Each switch names a concrete blocker and returns the resolved choice; do not restart.
- A Frame invariant about code location goes to Skeleton's boundary check; one about the shape of state or data goes to Organ; the rest and the oracle become Metabolism's verification.
- A Metabolism change that creates, removes, splits or merges modules, moves ownership, or changes dependency or check policy enters Skeleton first. A change whose natural fix is another special-case branch, correlated field or mode flag enters Organ first. Both return to Metabolism.
- Repeated friction in one module → Skeleton. Repeated friction with one constraint that neither rule nor code can defend → Discernment. Intent or scope change → Will. Pressure against a Soul tenet → a proposed amendment to the user.
- A project whose Status is `done` accepts fixes, upkeep and deletions; new capability goes through Will.
- Artifacts: `SPEC.md` (Soul, spirit, Frame, Found · Not doing, Amendments), `AGENTS.md` and a failing boundary command (skeleton), the code's own types, transition functions and enumerating tests (organs), `FRICTION.md` only for friction actually met.

## Task-local context

Skeleton establishes owners, entry points, contracts and executable boundaries; Metabolism and Organ read a task-sized portion of that structure, expanding for concrete unresolved questions. Read [Context navigation](references/context-navigation.md) when locating a change or deciding whether to expand, [Directed graph map](references/body/skeleton/graph-map.md) when adding graph navigation, and [Check policy](references/body/skeleton/check-policy.md) when establishing or changing static checks, public contracts or diagnostic exceptions.
