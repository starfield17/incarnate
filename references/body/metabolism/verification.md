# Verification integrity

## Contents

- [What tampering actually looks like](#what-tampering-actually-looks-like)
- [Two cases the four rules don't cover on their own](#two-cases-the-four-rules-dont-cover-on-their-own)
- [The check](#the-check)
- [The skip ratchet](#the-skip-ratchet)
- [Verify from outside the change](#verify-from-outside-the-change)
- [Fresh-context review](#fresh-context-review)
- [Done, and the stuck report](#done-and-the-stuck-report)

An agent that can edit both the implementation and the test has two ways to turn the suite green, and one of them is much shorter. This file exists to make the short one expensive and the honest one obviously available.

Nothing here assumes bad intent: a failing assertion and a wrong implementation present identically — as a red line in the output — and the local edit that clears the red line is the edit to the assertion.

## What tampering actually looks like

Ordered roughly by how often it happens and how well it hides.

**Disabling.** `@pytest.mark.skip`, `@pytest.mark.xfail`, `it.skip` / `xit` / `describe.skip`, `t.Skip()`, `#[ignore]`, `@Disabled`, `@Ignore`; GoogleTest's `GTEST_SKIP()` / `DISABLED_` test names and Catch2's `SKIP()`. Also renaming `test_foo` to `check_foo` so the runner stops collecting it, and moving a file out of the tests directory.

**Removing.** Deleting an assertion but keeping the test, so the test still counts as passing. Deleting an entire test case in a commit whose message is about something else.

**Weakening.** `assert result == expected` → `assert result is not None`. `assertEqual` → `assertTrue`. A tolerance widened from `1e-9` to `1e-2`. A regex matcher relaxed to `.*`. An exact list compared as a set, or by length. `assert x in (a, b)` where it used to be `assert x == a`.

**Mocking the thing under test.** Patching the function whose behavior the test exists to check, so it returns the expected value. The diff looks like ordinary test setup and the test still contains real assertions — that now assert the mock's configuration back to itself.

**Swallowing.** Wrapping the body in `try/except: pass`, or an assertion inside a conditional that is never true. A test that cannot fail is worse than a deleted one, because it reports success.

**Re-recording.** Snapshot and golden-file tests regenerated with `--update-snapshots` without anyone reading the new snapshot. The diff of the snapshot must be read out loud, not just the fact of regeneration.

**Moving the gate.** `continue-on-error: true` in CI, `--maxfail`, a `deselect` or `testpaths` narrowed in config, `|| true` appended to a make target, a timeout raised until a hanging test passes, retries added to a flaky test instead of a diagnosis. In C/C++, this also includes removing test registration/build targets, narrowing CTest filters, or disabling sanitizer instrumentation or standard `assert` via `NDEBUG`.

**Any diff to CI config, test-runner config, or a check's make target during an implementation task is out of tier.** Those files are the measurement. The same applies to compiler/type-checker strictness, analyzer severity, excluded paths, dependency policies and diagnostic baselines. Route a deliberate policy change to [Skeleton](../skeleton/guide.md), preserve the agreed behavior, and review its diff separately.

## Two cases the four rules don't cover on their own

**A test that is genuinely wrong** gets *deleted*, in its own commit, with the reason — not disabled. Deletion is honest and reversible; disabling is neither.

**A flaky test** is a bug report about the code or the test, not an exemption. Retries hide the report. If flakiness genuinely must be tolerated for now, the skip carries an issue reference and a date, and it counts against the ratchet like any other debt.

## The check

Run the bundled detector in [scripts/check_tests_intact.py](../../../scripts/check_tests_intact.py) (or copy it to `tools/check_tests_intact.py`) to compare tracked tests against a base ref and inspect new untracked tests. It fails when assertions went down, test files moved out of discovery, or disabled markers went up:

```bash
python3 <skill-dir>/scripts/check_tests_intact.py [base-ref]
```

Adapt test globs and macro patterns to the repository and keep discovery aligned with [tiers.md](tiers.md). Text counts include comments and inactive branches; they do not resolve build flags or test registration. If C/C++ tests use standard `assert`, prove an intentional failure still fails in the actual test build. A run with no executed tests is not a passing test run.

Counting assertions cannot see `assertEqual` becoming `assertTrue`, and no static check can see a mock that returns the expected value. It catches the mechanical half; the rest is what the tier-2 ordering rule ([tiers.md](tiers.md)) and fresh-context review of the test commit are for.

**Prove it works** the same way as any other gate — break it on purpose:

Use a disposable fixture, or save and restore only your probe edits. Add a disable marker, run the detector, and confirm it exits `1` naming the file. Also confirm the unchanged fixture passes. Never restore a whole file over existing user edits.

## The skip ratchet

The check above catches disables inside one change. For the pile that already exists across the repository, ratchet the count down over time using [ratchets.md](ratchets.md) and [scripts/ratchet.sh](../../../scripts/ratchet.sh):

```bash
grep -rEc "$DISABLE_PATTERN" tests/ | awk -F: '{s+=$2} END {print s+0}'
```

Mark legitimately permanent skips (platform-specific, requires-hardware) with a distinguishable helper (`skip_no_gpu`) excluded from the pattern, so the remaining number represents actual debt.

## Verify from outside the change

When the task changes observable behavior, the final check should exercise that behavior through the narrowest stable surface **outside the implementation being changed**. Prefer, in order:

1. the module's public API;
2. the CLI/HTTP/RPC boundary the caller actually uses;
3. an integration scenario that crosses the real seam.

Keep unit tests for localization, but use one outward-facing observation for the final claim when practical. Do not build a larger test framework to satisfy this rule; if no affordable outside surface exists, state what was observed and use the closest stable seam.

## Fresh-context review

Tier-2 and tier-3 changes get one review that does not inherit the implementation conversation **when the runtime can provide an independent reviewer/subagent**. If independent context is unavailable, produce the same inputs as a review packet for the next human or agent and continue without claiming that a self-review is fresh.

Give the reviewer only:

- the behavior or issue being changed;
- root and applicable module `AGENTS.md` facts/rules;
- the test change and implementation diff;
- the verification commands and their output.

Do **not** give it the implementation conversation, the implementer's chain of explanations, failed attempts, or a defense of the chosen design. Ask it to treat the implementation as untrusted and check behavior, contracts, failure semantics, and whether the tests could pass while the requested behavior is still wrong. For changes touching scripts, paths, CLI, tests, or release preparation, also check from a stranger's machine: flag hardcoded developer paths, hostnames, copied real-machine UUIDs/keys, single-distro assumptions, and undeclared external commands.

If a fresh reviewer cannot judge correctness without the author's conversation history, the behavior may be underspecified, the diff too broad, a repository fact missing, or a boundary leaking. Fix that problem or route the structural part to [Skeleton](../skeleton/guide.md).

## Done, and the stuck report

**Done** is the scenario from `SPEC.md`, or one sentence of observable behavior written before the work started. Report it by describing what you ran and what you saw from the narrowest stable surface outside the changed implementation when practical, not by describing the diff.

**Stuck** is what you produce when the change cannot be made without breaking one of the rules above:

1. What the change needs to do, in one line.
2. The smallest reproducible case of what fails.
3. Which rule blocks the obvious workaround — the tier boundary, the read-only test, the boundary check.
4. Two options with their costs, and a recommendation.
