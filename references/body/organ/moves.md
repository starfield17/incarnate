# Organ moves

## Contents

- [1 · Find the hidden state machine](#1--find-the-hidden-state-machine)
- [2 · Make illegal states unrepresentable](#2--make-illegal-states-unrepresentable)
- [3 · One source of truth](#3--one-source-of-truth)
- [4 · Parse at the boundary](#4--parse-at-the-boundary)
- [5 · Separate deciding from doing](#5--separate-deciding-from-doing)
- [6 · Decide failure and repetition](#6--decide-failure-and-repetition)
- [7 · Shape the interface for the caller](#7--shape-the-interface-for-the-caller)
- [Enumerating tests](#enumerating-tests)
- [Idioms by language](#idioms-by-language)

Read this at the step of the Organ loop you are on. Each move names the smell that calls for it, what to do, and how the move itself goes wrong. Language idioms are at the end; read only the one you need.

## 1 · Find the hidden state machine

**Smell:** status-like fields, booleans and optionals on one entity; conditions such as `if (a && !b)` repeated across callers.

**Move:** list the fields, multiply out the combinations the type allows, and mark the ones that can really occur. Name each real one. Write the table: state · data valid in it · event → next state · effects. Events nobody listed are usually where the bugs are.

**How it goes wrong:** inventing states nobody needs ("validating", "pre-queued") to make the diagram look complete. A state exists only if some behavior or data differs in it.

## 2 · Make illegal states unrepresentable

**Smell:** `!`, `unwrap()`, casts, or `assert x is not None` right after checking some other field; "this can't happen" comments.

**Move:** one variant per real state, carrying exactly the data valid in it. Distinct types for values that are confused at a cost: IDs of different entities, units, money with currency, validated versus raw strings.

**How it goes wrong:** encoding *everything* in types, including rules that change weekly (pricing policies, feature eligibility). Types hold structure; volatile business rules belong in a function with tests. Also: wrapping every `string` in a new type. Do it where a mix-up has actually happened or would be expensive.

## 3 · One source of truth

**Smell:** a field that must be "kept in sync" with another; a `count` next to the list it counts; a cache with invalidation spread over several call sites.

**Move:** store facts, derive the rest. If a derived value must be cached for cost, give it exactly one owner and one invalidation point, and say what staleness is acceptable.

**How it goes wrong:** recomputing something expensive on every access in the name of purity, or normalizing data that is legitimately a snapshot (an invoice must keep the price as it was, not as it is).

## 4 · Parse at the boundary

**Smell:** the same input validated in two layers; domain functions accepting `dict`, `any`, `map[string]interface{}`, or raw JSON; `try`/`catch` around field access deep in the interior.

**Move:** one parser per entry point turns untrusted input into domain values or a precise error. The interior accepts only domain values. A type assertion or cast is not parsing.

**How it goes wrong:** a parser that silently coerces (`"" → 0`, missing → default) and so hides the very errors it exists to catch. Defaults belong in the domain decision, stated, not in the parser.

## 5 · Separate deciding from doing

**Smell:** state transitions interleaved with I/O, so the lifecycle can only be tested with a network, a database or a clock.

**Move:** a pure function decides — `(state, event) → (next state, effects)` — and a thin executor performs the effects. Time, randomness and IDs are inputs, not calls. External paths, system tools, and firmware/device probes follow **explicit override → standard discovery → clear error**, and tests use synthetic fixtures rather than copied live-host output.

**How it goes wrong:** splitting a twenty-line function with one effect into a decider, an effect type and an interpreter. Use it when the lifecycle has more than a couple of states or when the effects are slow, flaky or dangerous to run in a test.

## 6 · Decide failure and repetition

**Smell:** an operation with retries, a queue consumer, a webhook handler, a multi-step write, or a background job, with no stated behavior for duplicates or partial completion.

**Move:** for each operation write down, near its contract:

- **Expected failures** — returned as values the caller must handle — versus **bugs**, which crash.
- **Partial failure** — what state remains if it stops halfway, and whether that state is visible, resumable or rolled back.
- **Repetition** — idempotent (with what key), deduplicated, or explicitly at-least-once with consumers that tolerate it.
- **Ordering and concurrency** — what happens when two run at once or arrive out of order: last-write-wins, version check, lock, or rejected.

**How it goes wrong:** catching everything and returning a generic error, which turns bugs into expected failures and makes both invisible. Or retrying an operation that is not idempotent.

## 7 · Shape the interface for the caller

**Smell:** boolean or mode parameters; arguments only valid in certain combinations; required call order (`init`, `open`, then `use`); a wrapper that forwards every call unchanged; or a public contract obscured by private implementation details.

**Move:** split mode-switched functions; make invalid combinations unrepresentable in the parameter type; make required order structural (a constructor returns the opened thing); delete pass-through layers; and make the contract directly discoverable using the language's normal structure. Aim for interfaces that are simpler than what they hide.

**How it goes wrong:** collapsing distinct operations into one "flexible" entry point, or hiding information the caller genuinely needs to decide (whether a call is slow, whether it can fail).

## Enumerating tests

An example test checks one path. An enumerating test checks the space, and grows by itself when the model grows.

```python
TRANSITIONS = {               # the state table, as data
    ("queued",  "start"):    "sending",
    ("sending", "ok"):       "done",
    ("sending", "err"):      "failed",
    ("sending", "cancel"):   "cancelled",
    ("failed",  "retry"):    "queued",
}

def test_every_pair_is_either_allowed_or_rejected():
    for state in ALL_STATES:
        for event in ALL_EVENTS:
            result = step(sample(state), sample_event(event))
            expected = TRANSITIONS.get((state, event))
            if expected is None:
                assert isinstance(result, Rejected), (state, event)
            else:
                assert result.next.s == expected, (state, event)
```

`ALL_STATES` and `ALL_EVENTS` must be derived from the types (`typing.get_args`, an enum's members), not typed out again — otherwise a new state silently escapes the test. In C/C++ without enum reflection, generate declarations and test cases from one list (for example, an X-macro); for C++ variants, derive alternatives with `std::variant_size` / `std::variant_alternative` and provide a sample factory for each. Watch it fail once by deleting a row from the table.

## Idioms by language

**TypeScript.** Discriminated unions with a literal tag; `switch` on the tag with an `assertNever(x: never)` default; turn on `@typescript-eslint/switch-exhaustiveness-check`. Parse with a schema library already in the repository (zod, valibot, io-ts) at the boundary; `as` is not parsing. Brand types (`string & { __brand: "UserId" }`) for IDs that get mixed up.

**Python.** One frozen `@dataclass` per state, `Upload = Queued | Sending | Failed | Done`; `match` with `case _: assert_never(u)` (`typing.assert_never`, 3.11+). Exhaustiveness is enforced only under pyright or mypy in strict mode — see [python.md](../skeleton/enforcement/python.md). `NewType` for IDs. Parse with pydantic or a hand-written function at the boundary; interior functions accept dataclasses, not `dict`.

**Rust.** Enums with data; `match` is exhaustive by the compiler — avoid `_ =>` arms on your own enums, since they defeat it. Newtypes for IDs and units. `TryFrom` as the single parser. Typestate (`Upload<Sending>`) only when a wrong transition would be expensive and the states are few.

**Go.** No sum types. Use a typed constant set for the state and the `exhaustive` linter (via golangci-lint) on `switch`; or a sealed interface (unexported marker method) with one struct per state and a type switch. Keep state changes inside one method on the owning type; unexported fields stop outside assignment.

**C#.** An abstract record with one sealed record per state, matched with a `switch` expression; treat CS8509 (non-exhaustive switch) as an error. Nullable reference types on, so a field that exists in only one state is not nullable in every state. One static `Parse`/`TryParse` per domain value.

**C.** An enum tag plus a union stores state-specific data, but the compiler does not keep tag and payload in sync. Hide the representation behind an opaque handle; constructors and the owner's transition function maintain that invariant. Use `-Wswitch-enum` as an error for missing cases, and enumerating tests for tag/payload consistency and rejected transitions. Distinct struct wrappers for IDs where mix-ups cost; one checked parser per boundary, with explicit status, ownership and cleanup semantics. See [c.md](../skeleton/enforcement/c.md).

**C++.** `std::variant` (C++17+) with one type per state; `std::visit` with explicit overloads, avoiding a generic catch-all that silently handles new alternatives. Decide throwing-update / valueless-state behavior. Distinct structs for IDs and units; RAII and `std::unique_ptr` for owned resources, with borrowed lifetimes stated. One parser returns domain values or the repository's error type (`std::expected` requires C++23); casts do not validate. See [cpp.md](../skeleton/enforcement/cpp.md).
