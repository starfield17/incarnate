# Soul

## Contents

- [The creed](#the-creed)
- [Three layers, one substance](#three-layers-one-substance)
- [The three links](#the-three-links)
- [The project's Soul block](#the-projects-soul-block)
- [Lineage — the convention that binds the layers](#lineage--the-convention-that-binds-the-layers)
- [Amendment and progressive compaction](#amendment-and-progressive-compaction)
- [Where a problem lives — the escalation ladder](#where-a-problem-lives--the-escalation-ladder)
- [Lifecycle: Status](#lifecycle-status)
- [Self-check](#self-check)

The failure this prevents: every rule in a repository is obeyed and the project has still become something nobody asked for. The tests are green, the boundaries hold, the prohibitions are respected — and a local photo organizer has grown accounts, a sync server and a plugin API, one well-reviewed change at a time. Nothing was violated because the one thing being lost was never written anywhere a rule could point to.

There are two souls in play, and they must not be confused:

- **Incarnate's own soul** — the creed: the few convictions every mode in this skill is built from. They are fixed, and listed below so that each guide's "one rule" can be read as a local form of one of them.
- **The project's soul** — what *this* project is, what it must never become, and which trade-offs it makes when two good things conflict. It belongs to the user, and lives in the `## Soul` block at the top of `SPEC.md`.

## The creed

| # | Conviction | Where it takes flesh |
|---|---|---|
| C1 | **A principle nothing checks is a wish.** Every adopted rule leaves a check that fails without asking its author. | Discernment pinning · Skeleton enforcement · Organ's invariant ladder |
| C2 | **The letter is easier to edit than the spirit.** When the result is hard and the measurement is easy to move, the measurement moves. Protect it; define done by the scenario. | Metabolism verification · tiers · ratchets |
| C3 | **Process and context are paid for by the change they alter.** A question, stage, document or loaded file is worth P(it changes the outcome) × cost of being wrong — and no more. Disclose progressively: load and expose only what the current step needs. | Every Step 0 · Will's one rule · Context navigation · Skill & repo hierarchy |
| C4 | **Propose, then listen.** People reject a concrete proposal far better than they generate requirements from nothing. | Design Dialogue · Will's challenged defaults |
| C5 | **Name the event.** Structure, abstraction, generality and alternatives are justified by what exists now, not by what might come. | Skeleton levels · Discernment's lift-to-class · Organ's budget |
| C6 | **Subtraction needs its own channel.** Nothing ordinary ever asks for a deletion or a "no". | do-not-build · Found · Not doing · entropy · rule retirement |
| C7 | **Honest endings are successes.** Use what exists, stuck, the default survives, done — each is a legitimate place to stop. | Every terminal state · project Status |

When two instructions in this skill seem to conflict, the creed decides. When a situation is not covered, reason from the creed rather than inventing a procedure.

## Three layers, one substance

| Layer | Question | Modes | Artifacts | How it dies |
|---|---|---|---|---|
| **Soul** | Why does it exist; what is it; what must it never become | (owned by the user; drafted by Will) | `## Soul` in `SPEC.md` | **Faith without works** — a tenet nothing descends from |
| **Spirit** | What exactly will be built, and by which path | Will · Discernment | `SPEC.md`: Done when, Decisions, Do not build, Frame | **Drift** — a goal quietly relaxed, a decision quietly reversed |
| **Body** | Where code lives, what shape its parts have, how it changes safely | Skeleton · Organ · Metabolism | `AGENTS.md`, `.claude/rules/`, code, checks, tests, `FRICTION.md` | **The letter kills** — every check green, the purpose lost |

The layers are not three departments. Each mode carries all three: its own conviction (soul), its decision procedure (spirit), and its artifact and check (body). What the layers share is one substance — the project's identity, stated as `Is` / `Is not`. A decision that cannot be traced to it is arbitrary; a check that cannot be traced to a decision is ritual.

## The three links

**Incarnation — downward.** A tenet becomes decisions and prohibitions; a prohibition becomes a check; the check runs against code. A frame that "evaporated" during implementation is a failed incarnation. The default direction of all work is downward: settle the higher layer just enough, then descend.

**Witness — upward.** The body is where the plan meets reality, and it must be able to say so:

| Channel | Carries | To |
|---|---|---|
| `FRICTION.md` | A rule was wrong, ambiguous or forced indefensible code | Skeleton / Discernment / Will via triage |
| `Found · Not doing` | Real problems outside the scope | Will, at the next scope decision |
| `Witnessed:` line | The Done-when scenario observed in the real delivery form | Status; a failed witness reopens Will |
| A user's report from real use | The thing does not do what it is for | Will |

**Discernment — across.** Any layer's claims can be tested: whether a tenet ever decides anything, whether a path moves the difficulty, whether a check measures the spirit or only the letter. See [Discernment](spirit/discernment/guide.md).

## The project's Soul block

Written at the top of `SPEC.md`, above everything else, because it is the generative rule for every case the lists below it did not anticipate.

```markdown
## Soul                         <!-- owned by the user; agents propose, never edit -->
Is:      <one line — what this project is, for whom>
Is not:  <the two or three things it is most tempted to become>
S1 <A> over <B> — rejects: <a tempting solution that would work>
S2 <A> over <B> — rejects: <…>
Status:  building | done | retired
Witnessed: <date · delivery form · what was observed>   <!-- once Done-when has been observed -->
```

Tests every line must pass:

- **The rejection test.** A tenet counts only if it rules out something tempting that would technically work. "Reliable over fast — rejects: optimistic writes without fsync" is a tenet. "High quality" rejects nothing; strike it. A tenet that has never decided anything is a slogan.
- **The elsewhere test.** Could this line be false for a different project? If not, it is an opinion the model already holds; delete it (the same test Skeleton applies to `AGENTS.md`).
- **At most three tenets.** More than three means none of them decides anything.

`Is not` names concept boundaries: a change can be clean at every module boundary and still violate the project by turning it into a different product. Check `Is not` before any change that adds a capability.

Proportion: T1 has no Soul block. T2 needs `Is` at most. T3 and T4 get the full block. For an existing repository without a `SPEC.md`, write a Soul block only when the user states the identity; do not reverse-engineer one from code.

## Lineage — the convention that binds the layers

Every addressable decision has an ID, and lower layers cite the higher entry they serve. There is no tool requirement; `rg` is enough.

| Prefix | Layer | Example |
|---|---|---|
| `S` | Soul tenet | `S2 Nothing lost over well organized — rejects: in-place rename` |
| `D` | Spirit decision | `D1 Ship as one double-clickable executable ← S1, T3` |
| `N` | Do-not-build entry | `N2 Source files are opened read-only ← S2 — check: tests/test_source_untouched.py` |
| `F` | Frame invariant | `F1 Every formula is emitted by ir/ — check: make frame` |

Rules:

1. A `D`, `N` or `F` entry cites its source with `← <ID>` when it has one. Entries derived purely from tier or delivery cite that instead (`← T3`).
2. Every `N` and `F` names how it is verified: `check: <command or test path>` when a command can fail on it, otherwise `review: <what a reader checks in the diff>`. Nothing else is permitted.
3. A check, test or config rule that exists because of a `SPEC.md` entry carries the ID in a comment: `# N2 ← S2`.
4. Organ invariants that serve a `SPEC.md` entry cite it the same way; purely local invariants need no ID.

Finding the dead, by hand:

```bash
rg -o '\b[SDNF][0-9]+\b' SPEC.md | sort -u        # declared IDs
rg -n '[#/] *[DNF][0-9]+ ←' --glob '!SPEC.md'     # body citing spirit
rg -n '\bN3\b'                                    # everything descended from N3
```

- A tenet with no `D`/`N` descendant and no `Is not` work is **faith without works**: either incarnate it or ask the user whether it still matters.
- A body citation of an ID that no longer exists is **ritual**: the reason is gone, the check remains. Retire it in its own commit (see rule retirement in [Entropy](body/metabolism/entropy.md)).

## Amendment and progressive compaction

| What changes | Who may change it | How |
|---|---|---|
| Soul (`Is`, `Is not`, `S`) | The user, explicitly | An agent may propose an amendment with its witness evidence; it never infers one from the user's later requests or tone |
| Spirit (`D`, `N`, `F`, Done when) | Will or Discernment re-entry, opened by the user or by new evidence | Update the entry, then only its descendants |
| Body (checks, tests, boundaries) | Metabolism / Skeleton, under tiers | Never loosened to make code pass; a wrong rule goes up through `FRICTION.md` |

Record an amendment where it happened, in one line at the bottom of `SPEC.md`:

```markdown
## Amendments
- 2026-10-09 S2: "only copy" → "copy or move on explicit choice" — user wants space reclaimed; affects N2, D3
```

After any amendment, `rg` the changed ID and revise exactly its descendants. Unaffected decisions stay in force; this is how "update the dependents" from [Design Dialogue](design-dialogue.md) becomes mechanical.

**Keep `SPEC.md` top-heavy as history grows.** The top of `SPEC.md` (`Soul`, `Spirit`, `Do not build`, and active `F#` invariants) is hot context read across sessions and partial reads. Once a Frame's comparative prose has been incarnated into executable `F#`/`N#` checks, fold or delete the scaffolding argument. If `Found · Not doing` or `Amendments` grows past ~10 lines, prune resolved items or move historical logs out of `SPEC.md` so the active contract stays under one page.

## Where a problem lives — the escalation ladder

Fix a problem at the lowest layer that can hold the fix. Climbing costs more each step and needs more evidence.

| Evidence | Layer | Goes to |
|---|---|---|
| A failing test, a bug, an ordinary change | Body | Metabolism |
| A fix that adds another special-case branch; the same condition checked in several places | Body — the shape of a part | Organ |
| The same module in repeated friction; ownership or dependency shape must change | Body — the skeleton | Skeleton |
| The same constraint in repeated friction that neither rule nor code can defend; two failures for different reasons | Spirit — the path | Discernment |
| `Found · Not doing` growing fast; decisions repeatedly pulling against Done-when | Spirit — the goal | Will |
| Several decisions pulling against the same tenet; a failed witness; the user describing a different product | Soul | The user, via a proposed amendment |

Agents resolve body and spirit questions inside their authorization. Soul questions are only ever proposed.

## Lifecycle: Status

- **building** — the normal state.
- **done** — Done-when has been witnessed in the delivery form. Metabolism accepts fixes that restore Done-when, security and dependency upkeep, and deletions. Any new capability is a Will re-entry, which starts by checking it against `Is` / `Is not`. A finished thing is allowed to stay finished; that is C7, not neglect.
- **retired** — no further changes except archiving and handover. Record where the replacement or the data went.

Status moves to `done` only after a witness. A test suite is not a witness; a run of the scenario in the form the user will actually launch is.

## Self-check

- Does every tenet name something it rejects? Would the line be false for another project?
- Did I infer a Soul change instead of proposing one?
- Does every `N`/`F` have a `check:` or `review:`? Do checks that serve the spec cite its IDs?
- Did I fix the problem at the lowest layer that can hold it, and climb only with the evidence the ladder asks for?
- Did I add capability to a `done` project without a Will re-entry?
