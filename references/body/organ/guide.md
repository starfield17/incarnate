# Organ

## Contents

- [Step 0 — Fast bailout and triggers](#step-0--fast-bailout-and-triggers)
- [Where Organ sits](#where-organ-sits)
- [The one rule that governs everything else](#the-one-rule-that-governs-everything-else)
- [The invariant ladder](#the-invariant-ladder)
- [The loop](#the-loop)
- [How organs degrade](#how-organs-degrade)
- [Budget](#budget)
- [The artifact and code-level progressive disclosure](#the-artifact-and-code-level-progressive-disclosure)
- [Worked case: an upload job](#worked-case-an-upload-job)
- [Self-check before you finish](#self-check-before-you-finish)

The failure this prevents: an agent adds file uploads. The record gets `isUploading`, `isDone`, `error?`, `progress` and `url?`. A bug report says a finished upload restarts when the user clicks retry; the fix adds `if (!upload.isDone)` to the retry handler. Another says the spinner shows next to an error; the fix adds `&& !upload.error` to the view. A third adds `isCancelled`. Six months later there are five booleans describing one lifecycle, thirty-two representable combinations of which five are real, and every caller carries its own private theory of which combinations can happen.

Nothing here crossed a module boundary, so Skeleton never saw it. Every change passed its tests, so Metabolism never objected. The design of the part itself was never anyone's job. Organ is that job: the shape of the state, data, operations and interfaces *inside* an owner.

## Step 0 — Fast bailout and triggers

Skip immediately when the task is T1, a straight-line script with no lifecycle or persisted data, a pure function with precise types, or an edit inside an existing model that already holds its invariants.

Run it, before writing the implementation, when any of these holds:

- **A lifecycle appears.** Anything with a status, phase, mode, retry, connection, session, order, job, document, or "pending".
- **Correlated fields.** Two or more booleans, optionals or status fields describe the same thing, or a field is only meaningful when another has a certain value.
- **Repeated conditions.** The same condition on the same data is tested in two or more places.
- **A crossing value.** A new data type is persisted, serialized, sent over a network, or read from a file or user.
- **Repetition and partiality.** An operation can be retried, run concurrently, interrupted midway, or delivered twice.
- **Patch-on-patch.** A bug fix's natural form is "add another `if`" at a caller. [Metabolism](../metabolism/guide.md) routes this here.

## Where Organ sits

[Skeleton](../skeleton/guide.md) decides **where** a capability lives and what may depend on what. Organ decides **what shape** the parts inside that owner have. [Metabolism](../metabolism/guide.md) governs **how** they change afterwards.

Organ never changes ownership or dependency policy; a model that needs a new module or a new dependency edge goes to Skeleton first. Organ reshapes a public contract only through Metabolism's tier 3. When the model keeps failing for reasons a better model would not fix, the path is in question: [Discernment](../../spirit/discernment/guide.md).

Consume settled inputs: Done-when, `Is not`, Soul tenets, `D`/`N` entries and any Frame invariant. A tenet such as "nothing lost over well organized" is often an Organ invariant waiting to be written down.

## The one rule that governs everything else

> An invariant that the code's shape does not hold is held by memory — and the next change will be made by someone who does not have that memory.

Agents, including the one that wrote the code, start every session without it. So the design question for every part is not "is this elegant?" but "**which invariants does this shape hold by itself, and which does it leave to be remembered?**" Good detailed design is the one that leaves the least to memory at the lowest cost.

## The invariant ladder

The same ladder as Skeleton's enforcement, one scale down. Put each invariant on the highest rung that is affordable:

1. **Unrepresentable.** The type cannot express the illegal value: a `url` field that exists only in the `done` variant; a `NonEmpty` list; units as distinct types. Nobody needs to remember anything.
2. **Unconstructible.** One constructor or parser is the only way in, and it rejects invalid input. Interior code may assume validity.
3. **Untransitionable.** One transition function is the only way state changes, and it refuses illegal moves. Fields are not assigned from outside it.
4. **Detected.** A test fails when the invariant breaks — preferably one that enumerates the space (every state × every event), not a single example.
5. **Comment.** Not a rung. A comment may explain a check; it never replaces one.

Moving an invariant one rung up is usually the single highest-value change Organ can make.

## The loop

Work through these in order; most tasks need only a few of them. Moves 1–7 are detailed, with idioms per language, in [moves.md](moves.md).

1. **Name the invariants.** At most five statements a third party could verify from the code: "a `done` upload has a URL and never changes again"; "attempts ≤ 3"; "an amount is never mixed across currencies". If you cannot name any, Step 0 should have skipped.
2. **Find the hidden state machine.** List every status-like field, boolean and optional on the entity. Count the combinations the type allows versus the combinations that are real. If the first number is larger, there is a state machine hiding in the fields. Write its table: state · data valid in that state · event → next state · effects.
3. **Make illegal states unrepresentable.** One variant per real state, carrying exactly the data valid in it. Replace correlated booleans with the variant they encode.
4. **One source of truth.** Every fact is stored in one place. Derived values are computed; if one must be cached, it has exactly one named place where it is invalidated.
5. **Parse at the boundary.** Untrusted data — JSON, files, user input, other services — is turned into domain values once, at entry. The interior never re-validates and never receives raw input.
6. **Decide failure and repetition semantics.** For each operation: which failures are expected outcomes (returned as values) and which are bugs (crash); what state remains after a failure halfway; what happens when it runs twice, concurrently, or out of order.
7. **Shape the interface for progressive disclosure.** A caller should use it correctly from the signature and contract alone, without reading `internal/` implementation files. No boolean mode parameters, no argument combinations that are invalid, no "call `init()` first". Prefer a deep interface — simple surface, substantial behavior — over a pass-through layer.
8. **Pin it.** Place each invariant on the ladder. Turn the state table into code (the transition function) and into a test that enumerates every state × event pair. Turn on the compiler or linter's exhaustiveness check so that a new state cannot be added without visiting every place that must handle it.

Where a choice here is consequential and the user's to make — a failure semantic visible to users, a state the product promises — use [Design Dialogue](../../design-dialogue.md) narrowly: propose the model and its trade-off. Otherwise decide; these are implementation details inside the contract.

## How organs degrade

Organs rarely start badly. They degrade, one locally reasonable fix at a time. Metabolism should treat each of these signals, seen in a diff, as a route to Organ before the fix lands:

| Signal in the diff | What it usually means | Move |
|---|---|---|
| A new `if` at a caller testing a status-like field | A state is missing from the model | Find the hidden state machine |
| A new boolean on an entity that already has a status | A second state machine is forming beside the first | Merge into one set of variants |
| `!`, `unwrap`, `cast` or `assert x is not None` right after checking a different field | A correlation the type does not hold | Make it unrepresentable |
| The same condition on the same data added in a second place | A missing concept or derived property | Name it once; derive it |
| A function gains a boolean parameter | Two operations sharing one name | Split it |
| Validation of the same input in two layers | The trust boundary is unclear | Parse once at entry |
| A retry, queue or webhook added with no statement of duplicates | Repetition semantics undecided | Decide them, then pin |

A fix that reshapes the model instead of adding the branch is usually smaller over the next ten changes and larger in this one. Classify it by its diff under Metabolism's tiers like any other change.

## Budget

- **At most one model per entity.** Not a model plus a view-model plus a DTO for the same lifecycle, unless a boundary really separates them.
- **No state-machine library or framework** for a model a reader can hold in their head. An enum, a transition function and a table test are the default. Name the event that makes a library necessary (C5).
- **No ceremony beyond the rung you need.** Typestate generics, phantom types and builder chains are justified only when the lower rung has actually failed or the invariant is expensive to break.
- **Do not split what is truly independent.** Two booleans that vary independently are two booleans, not four states. The test is whether some combinations are impossible.

## The artifact and code-level progressive disclosure

The code is the artifact: the variant type, the single constructor or parser, the transition function, and the enumerating test. No separate design document.

Structure the source file itself by **reread frequency (top-down disclosure)** so that an agent inspecting the top of the file (`head -n 80`) or reading the module's public surface sees the entire contract without scrolling through implementation plumbing:

1. **Top of file (Level 1/2 contract readout):** The state table comment (when the code cannot show it at a glance), the exported variant/domain types, the boundary parser signature, and the pure transition or entry function signature with its caller-visible failure and idempotency semantics.
2. **Bottom of file or `internal/` (Level 3 implementation):** Effect executors, private helpers, wire-format adapters, and low-level utilities.

Invariants that serve a `SPEC.md` entry cite it in a comment (`// I: done is terminal ← N4`), per the lineage convention in [Soul](../../soul.md). Invariants that matter to callers belong in the public contract, as [Check policy](../skeleton/check-policy.md) describes.

## Worked case: an upload job

**Before.** The degraded record from the opening:

```ts
interface Upload {
  isUploading: boolean; isDone: boolean; isCancelled: boolean;
  error?: string; progress: number; attempts: number; url?: string;
}
```

Three booleans and two optionals allow 32 shapes; five are real. Invariants nobody can see: a URL exists only when done; done is final; retries stop at three.

**State table.**

| State | Valid data | Event → next | Effect |
|---|---|---|---|
| queued | attempts | start → sending | open request |
| sending | attempts, sent, total | progress(n) → sending · ok(url) → done · err(e) → failed · cancel → cancelled | — |
| failed | attempts, reason, retryable | retry → queued(attempts+1) when retryable and attempts < 3 | — |
| done | url | *(none — terminal)* | — |
| cancelled | — | *(none — terminal)* | abort request |

**After.**

```ts
type Upload =
  | { s: "queued"; attempts: number }
  | { s: "sending"; attempts: number; sent: number; total: number }
  | { s: "failed"; attempts: number; reason: FailReason; retryable: boolean }
  | { s: "done"; url: URL }
  | { s: "cancelled" };

// The only way an Upload changes. Pure: returns effects, performs none.
function step(u: Upload, e: UploadEvent): { next: Upload; effects: Effect[] } | Rejected
```

**Pinned.**

- "URL exists only when done" → rung 1: the field exists only in that variant.
- "done and cancelled are terminal; at most three attempts" → rung 3: `step` returns `Rejected`; nothing else assigns state.
- The table → rung 4: one test iterating over every state × event pair, asserting the listed transitions and `Rejected` for all others. Adding a state without extending the table fails it.
- A new variant → the compiler: `switch (u.s)` with `assertNever` in each consumer.
- Repetition → decided: each upload carries an idempotency key, so a retry after a lost `ok` cannot create a second file. That decision is a contract fact, recorded next to the upload API.

Because `step` performs no I/O, the whole lifecycle is tested without a network; an executor applies the returned effects. That separation is what made the enumerating test cheap enough to write.

## Self-check before you finish

- Can I name each invariant, and which rung of the ladder holds it?
- Do the representable states equal the real states? Did I count?
- Is there exactly one place where state changes, and one where untrusted data becomes a domain value?
- Is every fact stored once, with derived values computed or invalidated in one named place?
- For each operation, did I decide what happens on failure halfway, on retry, and on duplicate delivery?
- Can a caller use the interface correctly from the top of the contract file alone, without reading `internal/` implementation details? Any boolean mode flags left?
- Are exported variant types, state tables, and entry signatures placed at the top of the file above private helpers?
- Will adding a new state fail a compile or a test until every handler is updated?
- Did I add a library, framework or type-level machinery whose necessity I cannot name?
- Did I change ownership or a dependency edge? That was Skeleton's, not mine.
