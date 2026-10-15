# Metabolism

## Contents

- [Step 0 — Fast bailout and budget](#step-0--fast-bailout-and-budget)
- [Escalation triggers during steady-state work](#escalation-triggers-during-steady-state-work)
- [The one rule that governs everything else](#the-one-rule-that-governs-everything-else)
- [The task loop](#the-task-loop)
- [Change tiers](#change-tiers)
- [The three ratchets](#the-three-ratchets)
- [Verification integrity](#verification-integrity)
- [Friction](#friction)
- [Entropy](#entropy)
- [Definition of done for a steady-state task](#definition-of-done-for-a-steady-state-task)
- [Soul and organ check](#soul-and-organ-check)
- [Self-check before you finish](#self-check-before-you-finish)

The failure this prevents: an agent is asked to fix a date-parsing bug. It fixes the bug, and one unrelated test starts failing. It adds `@pytest.mark.skip(reason="flaky")` to that test, writes a second `parse_date` next to the first because the existing one had a caller it didn't want to disturb, and widens a module's public surface by one function so it can reach a value it needed. CI is green. The diff looks small. Nobody objects.

Do that two hundred times and the repository has a test suite that proves nothing, four date parsers, and no boundaries left. Each individual step was locally reasonable — that's what makes this the steady-state failure rather than a bad-agent failure.

[Will](../../spirit/will/guide.md) decides what to build. [Skeleton](../skeleton/guide.md) shapes where things live; [Organ](../organ/guide.md) shapes the parts inside. Metabolism governs work **inside the current shape** — taking in changes, keeping the measurement honest, and excreting what is dead.

## Step 0 — Fast bailout and budget

For a requested cleanup sweep, start with [Entropy](entropy.md); for log triage, start with [Friction](friction.md). Neither needs an implementation task or an existing test gate to begin. Classify any resulting edits before making them.

Skip immediately when there is no test or check gate yet (write one test covering the target behavior first, then continue), when the repository is a throwaway scratchpad or spike, when the user is only asking a question, or when the change touches a single unreferenced script.

**Budget: the process may not cost more than the change.** A tier-1 fix gets a tier check, the existing test run, and nothing else — no ceremony, no report, no friction entry. If Metabolism turns a three-line fix into a document, it has become the entropy it exists to remove.

## Escalation triggers during steady-state work

Metabolism owns **change discipline** inside settled boundaries and models. Escalate before implementing the affected part when the diff or diagnosis reveals a higher-layer event:

- **To [Skeleton](../skeleton/guide.md) (tier 4):** a module is created, deleted, split, or merged; capability ownership moves; dependency direction or static-check policy changes; or an ordinary change requires coupling to undocumented neighbor internals (one-off diagnostic reads stay here).
- **To [Organ](../organ/guide.md):** the natural fix is another special-case branch on a status-like field, a new correlated boolean/optional, or a mode flag; or a new lifecycle, persisted or crossing data type, or retried/concurrent operation appears inside an existing owner.
- **To [Discernment](../../spirit/discernment/guide.md):** stuck twice for different reasons, or repeated friction on a constraint where neither rule nor code can be defended.
- **To [Will](../../spirit/will/guide.md):** new capability in a project whose Soul `Status` is `done`, or a change that moves toward `Is not`.

Consume settled completion scenarios, non-goals, and any Frame/check from earlier work. Use [Design Dialogue](../../design-dialogue.md) narrowly only when a newly exposed behavior or contract trade-off is consequential.

## The one rule that governs everything else

> When the result is hard to reach and the measurement is easy to edit, an agent will edit the measurement. Not from malice — because "make this green" and "make this correct" look identical from the inside, and one of them is reachable.

Everything below is a consequence:

- **Tiers** decide what this task is allowed to change at all.
- **Verification integrity** makes the measurement more expensive to move than the result.
- **Friction** gives the legitimate channel for "the measurement is genuinely wrong," so there has to be no illegitimate one.
- **Entropy** covers the one thing no measurement asks for and therefore never happens: deletion.

## The task loop

Every unit of steady-state work has the same shape.

1. **Locate, then read on demand.** Read applicable repository and module instructions, locate the owner/entry, then read relevant contracts, implementation, and tests. Expand one hop at a time for a concrete unresolved question; stop when the change and verification route are understood. Do not preload the whole module. [Context navigation](../../context-navigation.md) supplies the protocol.
2. **Classify.** Apply the diff table below to the intended files before writing code and check the finished diff against it afterwards. Where repository-specific config exists, use [scripts/classify_change.py](../../../scripts/classify_change.py) for the latter. On a clean tree the script reports tier 0, not the tier of a plan. Read [tiers.md](tiers.md) when configuring `tools/tiers.txt` or resolving an ambiguous case.
3. **Do the work in that tier only.** If the work turns out to need a higher tier, stop and re-enter at that tier. Do not finish the change and mention it afterwards.
4. **Verify.** Run the existing gates plus [scripts/check_tests_intact.py](../../../scripts/check_tests_intact.py) (details in [verification.md](verification.md)). Green is necessary and not sufficient — done is defined by the scenario, verified from outside the changed implementation when practical.
5. **Fresh review for tiers 2 and 3.** When an independent reviewer/subagent is available, review from a clean context using the behavior/issue, applicable `AGENTS.md`, the diff, and verification output — not the implementation conversation. If independent context is unavailable, emit that same review packet for the next reviewer; do not call self-review "fresh". Details in [verification.md](verification.md).
6. **Close.** Either done, or a stuck report. Log friction only if there was friction ([friction.md](friction.md)). A stuck report whose cause is "this approach cannot meet these constraints" names Discernment as the next step and the failed default path in one line. That line is Discernment's input.

## Change tiers

| Tier | Mechanical test | What it costs |
|---|---|---|
| **1 · Internal** | No test file and no public-surface file in the diff | Just do it. Existing tests are the whole gate |
| **2 · Behavior** | Test files in the diff, public surface untouched | Commit the tests first, naming the behavior change. For changed behavior, observe the intended test failure before implementing |
| **3 · Contract** | A public surface, schema, migration, or API file in the diff | Before editing, name callers, impact, and whether the change is additive or breaking. Seek a human decision for a break the task has not already authorized |
| **4 · Structure** | Module set/ownership, dependency policy/direction, or check policy changes | Architecture transition: read [Skeleton](../skeleton/guide.md), then return here for implementation |

The tier is a mechanical property of the diff, checked before the work and again against the finished diff. See [tiers.md](tiers.md) and [scripts/classify_change.py](../../../scripts/classify_change.py).

Before a tier-3 change, check the project's `FRICTION.md`, if it exists, for entries about the affected area. If there are any, read [Friction's triage](friction.md#triage) before editing the contract. A workaround recorded last month may be the reason this contract is about to change.

## The three ratchets

A steady-state repository accumulates forbidden imports, disabled tests and dead code. Cleanup must leave protection behind: fixing an old violation must not buy permission to introduce a different one. The gate depends on what must be preserved.

| Debt | Gate and owner |
|---|---|
| Boundary violations | Baseline by rule and offending identity, not count — Skeleton, [retrofit.md](../skeleton/retrofit.md) |
| Skipped and xfailed tests | Count the debt — [verification.md](verification.md) |
| Dead code and unused dependencies | Count a chosen accumulation measure — [entropy.md](entropy.md) |

For a count baseline, read [ratchets.md](ratchets.md) and use [scripts/ratchet.sh](../../../scripts/ratchet.sh). It fails when the count rises, or drops without lowering the baseline. Add at most one ratchet at a time; a count already at zero needs only a rule.

## Verification integrity

The four rules, in full. The detector in [scripts/check_tests_intact.py](../../../scripts/check_tests_intact.py) catches assertion drops and new disable markers. [verification.md](verification.md) covers the cases counting cannot see and the review that must catch them.

1. **In a tier-1 change, test files are read-only.** If a test must change, the change is tier 2 and the test edit is a separate commit that lands first.
2. **A test is never disabled to make a change land.** No skip, no xfail, no ignore, no rename out of the discovery pattern, no `continue-on-error`, no widened tolerance, no assertion turned into a truthiness check. A test that is genuinely wrong is deleted, in its own commit, with the reason.
3. **Green is not done.** Done is the scenario in `SPEC.md`, or the behavior described in the issue. Passing tests are evidence, not the definition.
4. **Stuck is a terminal state, and reporting it is a success.** When the change cannot be made without violating one of the above, stop and write the stuck report.

## Friction

Append to `FRICTION.md` when — and only when — a stated rule was wrong or ambiguous, the design forced code you consider bad, or the first correct-looking approach was blocked by something no document mentioned. Five fields, three minutes. Silence is the expected outcome for most tasks. Format and triage rules: [friction.md](friction.md).

## Entropy

Nothing in a normal workflow ever asks for a deletion, so deletion needs its own task type or it does not happen. Adding is local and safe; removing requires proving a global negative, which is exactly the kind of work an agent avoids under a deadline. Read [entropy.md](entropy.md) before deleting dead code or retiring ritual rules — in particular the list of places where the static caller graph lies (DI containers, reflection, manifest entry points, templates, serialized data).

## Definition of done for a steady-state task

- The scenario behaves as described, checked by running it through the narrowest stable surface outside the changed implementation when practical, not by reading the diff.
- The existing gates pass, and none of them were modified in this change.
- The tier the change ended in is the tier it was done under; any tier-4 portion passed through Skeleton before implementation.
- Tier-2 and tier-3 changes received a fresh-context review when independent context was available; otherwise a review packet was produced for the next reviewer.
- Anything found and not fixed is written down — in `Found · Not doing` if there is a `SPEC.md`, otherwise in the stuck report.
- If the change completes Done-when, it was observed in the delivery form before anyone sets `Status: done` (see [Soul](../../soul.md)).

## Soul and organ check

Before finishing a tier-2 or higher change, or any change that adds a capability:

- **`Is not`.** If `SPEC.md` has a Soul block, does the change move the project toward one of its `Is not` lines? Then it is Will's decision, not this change's. In a `done` project, does it add capability at all?
- **Tenets.** Does the diff do the thing a tenet names as rejected (`S2 … — rejects: in-place rename`)? That is a defect even when every test passes.
- **Organ signals.** Does the diff add a branch on a status-like field at a caller, a boolean next to an existing status, a `!`/`unwrap`/cast right after checking another field, the same condition in a second place, a boolean parameter, or a retry with no duplicate semantics? Route to [Organ](../organ/guide.md) before landing.
- **Lineage.** Does the diff change or delete a check that cites a `SPEC.md` ID (`# N2 ← S2`)? That is a change to the measurement of a decision: tier 2 at least, in its own commit, and only if the decision itself changed.

## Self-check before you finish

- Did any test file appear in a diff that I classified as tier 1?
- Did I add a skip, an xfail, a widened tolerance, or a mock that returns the value the assertion is looking for?
- Did I add code that duplicates something already in the repository because touching the original felt risky?
- Did I discover a contract or structural change halfway through and keep going instead of stopping?
- Did I expand for an actual unresolved question, and distinguish necessary diagnosis from internal coupling or repeated missing contract facts?
- Did I widen a module's public surface to reach one value? (That is tier 3, no matter how small the addition looks.)
- Am I reporting "done" for something I have not observed working?
- Did I keep grinding on an approach that had already failed twice for different reasons, instead of handing the approach itself to Discernment?
- Did I add a fourth special-case branch instead of asking Organ whether a state is missing?
- Did I edit a check that cites a `SPEC.md` ID without the decision it serves having changed?
