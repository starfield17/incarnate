# Check policy and public contracts

For a public-contract change within settled ownership and check policy, read [Make the contract express the invariant](#make-the-contract-express-the-invariant) and stay in Metabolism tier 3. Establishing or changing check policy enters Skeleton, which owns the policy and structural wiring. Metabolism executes the existing gates and protects verification integrity; a type error alone does not reopen policy.

## Establish a useful gate

1. Inspect the installed toolchain, checked paths, existing commands, CI, and current diagnostics. Reuse the repository's checker; do not add a competing checker without a specific gap.
2. Propose the smallest relevant policy: strict typing on owned code, checked public surfaces, useful bug-finding diagnostics, and the existing boundary command. A request to strengthen checks authorizes reversible setup; it does not require a new approval round.
3. Compose these into the existing public check command and blocking CI. A bundler, editor highlight, or dev server is not evidence that a type checker ran. Tool failure, invalid config, missing tools, or zero discovered inputs must not be reported as clean analysis.
4. Pin tool versions using existing SDK/lockfile conventions. Read only the applicable language reference; verify settings against that installed version before claiming the gate works.
5. Prove a valid case passes and an intended violation fails with the right diagnostic. Use representative probes, not a large test suite mirroring every flag. Restore only probe edits; preserve user changes.

**Separate host facts from tracked files.** Keep committed `AGENTS.md`, scripts, configs, tests, and docs host-agnostic: put developer home directories (`/home/...`, `/Users/...`, `C:\Users\...`), hostnames, and local virtualenv/toolchain paths in shell `PATH` or env vars, never in tracked files. Make the check script itself portable across machines (avoid assuming an optional tool like `rg` or a single-distro system path without a fallback or clear missing-tool error). For T3/T4 or published repositories, wire a lightweight host-leak scan into the aggregate check command and copy the host-agnostic rule into root `AGENTS.md` so later sessions enforce it without reloading this skill.

Prefer diagnostics about types, nullability, unchecked access, async misuse, exhaustiveness, and real resource handling over blanket style enforcement. Do not enable every rule just to maximize a strictness score. Existing debt uses the retrofit procedure; strict code must not become excluded code.

## Keep diagnostics useful in context

Run the full required gate even when reading only a local slice. Prefer concise success summaries and failure diagnostics naming rule, path/symbol, actual mismatch, and a reproduction command. Keep full logs available on demand; a shortened display must preserve exit status, operational failures, and visibility of omitted diagnostics. Navigation scope never silently narrows CI/check scope.

## Make the contract express the invariant

Public surfaces declare inputs, outputs, failure semantics, state transitions, and responsibility for validating external data. Use distinct state/result variants when optional fields otherwise allow invalid combinations. Distinguish IDs or units when confusing them has a concrete cost. Keep language-specific types and schemas as the source of truth; avoid duplicating them in prose.

Do not force an agent to inspect implementation for important caller semantics. For example, `save(record): Promise<void>` does not state whether duplicate IDs replace or reject, whether completion means durable persistence, or whether failure can leave partial state. Specify only the semantics this project promises, near the contract, and verify them behaviorally through Metabolism. Do not duplicate exported names/types in instruction files.

At JSON, network, file, or plugin boundaries, validate untrusted values at runtime before treating them as domain values. A TypeScript assertion, Python cast, C# null-forgiving operator, or C/C++ pointer or enum cast is not validation. Type annotations and schemas cannot prove prices, authorization, retry/idempotency behavior, or other business semantics: hand those observations to Metabolism's behavior verification.

## Protect against bypasses

Skeleton records which config, CI entry points, boundary manifests, and baseline files define the measurement. Metabolism treats changes to those files as verification-policy changes, using its existing tier ordering and review rather than asking for permission again on authorized work.

- Detect prohibited escape hatches with the available typed lint/analyzer rules. Review what cannot be detected automatically; do not claim a prose rule is compiler-enforced.
- Inspect newly introduced `any`/`Any`, assertions/casts, null-forgiving operators, diagnostic ignores, analyzer disables, unchecked/unsafe code, excluded paths, and manifest/visibility expansions. Judge their actual scope; a safe const assertion or checked conversion is not automatically a defect.
- Require a narrow reason and an alternative check for a necessary exception. Put exceptions at the untyped/external adapter, not across the domain. Reject global suppression or weakening the gate merely to make implementation pass.
- Exception additions, baseline increases, and check configuration changes receive a separate reviewable diff with the behavior/reason identified. Separate review does not create a new authorization requirement.
- An agent with write access to both code and gates can change both. A real trust boundary requires CI/review or permissions outside that agent's editable workspace; local lint alone cannot supply it.

## Handoff

Record in the existing root/module instructions: exact check commands, checked scope, public contract location, external-data validation owner, and any narrow exception plus its alternative check. Omit fields irrelevant to the module. Hand these facts and remaining limitations to Metabolism; no new report or mandatory architecture layer is needed.
