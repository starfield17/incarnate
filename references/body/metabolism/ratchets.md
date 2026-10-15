# Ratchets

A ratchet turns a rule nobody can obey today into a gate that works today. Instead of "there must be no skipped tests" — false, and therefore ignored — it says "there are 34 skipped tests, and 35 fails the build."

Use one when the honest current count is not zero and getting it to zero is a project. If the count is already zero, do not add a ratchet: a rule that says "never" is cheaper and clearer.

## The script

Copy the bundled monotonic ratchet runner from [scripts/ratchet.sh](../../../scripts/ratchet.sh) into `tools/ratchet.sh` (or invoke it directly) and wire it into the aggregate `check` target alongside [scripts/check_tests_intact.py](../../../scripts/check_tests_intact.py).

Each counting command must exit successfully and print one non-negative decimal integer. A command that fails has measured nothing, even if its last line looks like a count. The runner rejects failed commands and malformed output with exit `2`; it leaves their stderr visible.

In this example, set `COUNT_BOUNDARIES`, `COUNT_SKIPS` and `COUNT_DEADCODE` to the repository's verified counting commands:

```makefile
check: test types boundaries tests-intact entropy

boundaries:
	./tools/ratchet.sh boundaries tools/baselines/boundaries \
	  $(COUNT_BOUNDARIES)

tests-intact:
	python3 tools/check_tests_intact.py origin/main
	./tools/ratchet.sh skips tools/baselines/skips \
	  $(COUNT_SKIPS)

entropy:
	./tools/ratchet.sh deadcode tools/baselines/deadcode \
	  $(COUNT_DEADCODE)
```

Do not hide a failing checker behind `wc -l` or another successful pipeline stage. A counting adapter must distinguish findings from an operational failure using the checker's documented exit statuses. Verify the zero, non-zero and failure cases before wiring it in.

## Why it also fails when the count goes down

This looks wrong the first time and is the load-bearing part.

If a decrease passes silently, the baseline file stays at the old number, and that slack is spent — silently — by the next change that adds a violation. Cleanup work produces no lasting protection, and the count drifts back up over a few months with every individual build green. Forcing the baseline down in the same commit as the cleanup is what makes the ratchet monotonic, which is the entire point of calling it a ratchet.

The cost is one number edited per cleanup commit. That is also a benefit: the diff shows the number moving, so progress is visible in review instead of being invisible work.

## Rules that make ratchets survive

**One counter per thing, and prefer per-module counters to one global number.** A single number lets a new violation in module A hide behind a fix in module B. `lint-imports` reports per contract; keep them separate.

**The baseline file is versioned and its changes are reviewed.** A baseline raised in the same commit as a feature is the failure mode this whole mechanism exists to prevent — it is the boundary-check equivalent of editing the test. Raising a baseline is a tier-2 event: separate commit, stated reason.

**Never auto-update the baseline.** A make target that writes the current count is a ratchet with the pawl removed.

**Cap the number of ratchets at three.** Every ratchet is a build failure someone must interpret at an inconvenient moment. Boundaries, disabled tests, dead code — those three cover the accumulation that actually compounds. A fourth mostly teaches people to run `make check -k`.

## Adding one to an existing repository

1. Run the counting command. Get the real number. Do not flinch at it — the number is the reason the ratchet exists rather than a rule.
2. Commit it as the baseline, alone, with a message saying what it counts.
3. Add a violation on purpose and confirm the build fails with a message that names what to do. A ratchet that has never failed has not been shown to work, and the usual cause of a silent pass is a counting command that matches nothing and prints `0` forever.
4. Only then hand out cleanup tasks. "Lower `tools/baselines/skips` by one" is an unusually good agent task: self-contained, unambiguous success condition, and impossible to fake without editing a file that shows up in review.
