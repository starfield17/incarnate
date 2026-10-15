# Friction

Implementation is where design errors surface first. By default that information is destroyed at the end of the session: the agent works around the problem, the workaround ships, and the wrong rule survives to cause the same detour next month — with a different agent, which will invent a different workaround.

`FRICTION.md` is the reverse channel. It is the counterpart to `SPEC.md`'s `Found · Not doing`: that one collects work outside the scope, this one collects **rules that were wrong**.

**Received, not manufactured.** Everything recorded in the project's `FRICTION.md` is friction *received*: reality pushed back on a rule during real work. [Discernment](../../spirit/discernment/guide.md) manufactures friction on purpose, before code exists, against a path nobody has tested yet. Keep the two apart — speculative objections do not belong in the log, because they would drown out the evidence. A constraint that keeps producing entries is often a frame failing in slow motion.

## The bar for writing an entry

One of these actually happened:

- A stated rule — a prohibition in `SPEC.md`, a boundary in `AGENTS.md` or `.claude/rules/`, a documented invariant — turned out to be wrong, ambiguous, or inapplicable here.
- The design forced code you would not defend.
- The first approach that looked correct was blocked by something no document mentioned, and finding out cost real time.

None of those happened? Write nothing. This matters more than it sounds: a log with an entry per task is a form, forms get filled in with "no issues encountered," and once a file is 80% noise nobody triages it and the channel is dead. Rarity is what makes the entries worth reading.

Not friction: the task was hard; a test failed and you fixed it; you had to read three files; you disagree with a naming convention.

## Format

Append-only. Newest at the top, so triage reads down and stops at the line it recognizes.

```markdown
## 2026-08-28 · export: add tenant_id to the CSV header
constraint: modules/export must not import modules/billing (root AGENTS.md)
happened:   the tenant's display currency lives in billing.Tenant; the header needs it
workaround: passed currency in as a parameter, 3 call sites changed
proposal:   move Currency into core, or give export a port billing implements
```

Five fields, three minutes. Constraint first, because triage groups by constraint — the same rule appearing three times under different tasks is the signal, and it is invisible if entries are organized by task.

`proposal` may be `none — flagging only`. An entry with no proposal is still useful; an entry with no `constraint` is a diary.

## Triage

Triage decides what work is warranted. Classify resulting edits under [Metabolism's change tiers](guide.md#change-tiers) before applying them; a rule change can alter check policy as surely as a feature can.

Not continuous. Batch it, at either of these two moments:

- `FRICTION.md` has ~10 untriaged entries.
- Before starting a tier-3 change in an area that has entries. The friction is about to become expensive, which makes this the cheapest possible moment to act on it.

Every entry leaves triage with exactly one of these outcomes:

| Outcome | When | What it produces |
|---|---|---|
| **Change the rule** | The constraint is wrong, or right for a reason that no longer holds | Edit `AGENTS.md` / `.claude/rules/` / `SPEC.md` / the check. The check changes too, or the rule was never real |
| **Change the code** | The rule is right and the code is on the wrong side of it | A tier-2 or tier-3 task, scheduled |
| **Clarify** | The rule is right but was read wrong, twice | One added sentence at the point of confusion (in the applicable module `AGENTS.md` or path rule) — not a new document |
| **Close as noise** | One-off, or the friction was the author's | Delete the entry. Say nothing further |
| **Reframe** | Neither the rule nor the code can be defended; the approach is what produces the friction | A [Discernment](../../spirit/discernment/guide.md) run. Its invariant replaces the rule, and its check replaces the old one in the same commit |
| **Reshape** | The rule is right, but the part's model keeps forcing special cases around it | An [Organ](../organ/guide.md) pass on the part named in the entries |
| **Ask the soul** | The rule traces (`← S2`) to a tenet, and the friction is the tenet itself colliding with what the user now wants | A proposed [Soul](../../soul.md) amendment, with the entries as evidence. The user decides; nothing is loosened until they do |

Then move triaged entries to a `## Resolved` section with the outcome appended, or delete them. Either is fine; leaving them in place is not, because the count is the trigger for the next triage.

**The rule for the rule-change outcome:** if a constraint gets changed, the mechanism that enforced it changes in the same commit. If the constraint has an ID, `rg` the ID to find every mechanism — that is what the citation is for. A rule loosened in prose while the check still enforces the old version produces the worst state available — the agent is told one thing and punished for another, and it will learn to trust neither.

## What to do with a repeat

Two entries naming the same constraint is the threshold for acting. One is an anecdote; the second is evidence the rule is mis-specified rather than the situation being unusual.

Two entries naming the same *module* — different constraints, same place — mean something different: the boundary is probably in the wrong location. Re-enter [Skeleton](../skeleton/guide.md) even if the repository is mature; this is an architecture-transition signal, not ordinary Metabolism cleanup.

Two entries naming the same constraint, where triage cannot pick "change the rule" or "change the code" without the other side winning the argument, mean something else again: the rule and the code are both downstream of an approach that is wrong. That is the **Reframe** outcome — hand the approach to [Discernment](../../spirit/discernment/guide.md), with the entries as its breakpoints.

## Feeding it back to Will

Entries whose proposal is "this constraint should not exist" and which survive triage are the input to the next round of spec work, alongside the `Found · Not doing` list. Re-enter [Will](../../spirit/will/guide.md) only when that work reopens the project's goal or scope; ordinary refinements stay in Metabolism.
