# Will

## Contents

- [The one rule that governs everything else](#the-one-rule-that-governs-everything-else)
- [Step 0 — Decide whether to run at all](#step-0--decide-whether-to-run-at-all)
- [Proposal-first intent work](#proposal-first-intent-work)
- [Step 1 — The fork: do they want the thing, or want to make the thing?](#step-1--the-fork-do-they-want-the-thing-or-want-to-make-the-thing)
- [Step 2 — Prior art (consumer intent only)](#step-2--prior-art-consumer-intent-only)
- [Step 3 — Tier and delivery, via challenged defaults](#step-3--tier-and-delivery-via-challenged-defaults)
- [Step 3b — Frame, when the path is not obvious](#step-3b--frame-when-the-path-is-not-obvious)
- [Step 4 — Derive the do-not-build list](#step-4--derive-the-do-not-build-list)
- [Step 5 — Terminate, one of three ways](#step-5--terminate-one-of-three-ways)
- [Step 6 — Draft the Soul](#step-6--draft-the-soul)
- [The artifact](#the-artifact)
- [How the four canonical cases resolve](#how-the-four-canonical-cases-resolve)
- [Self-check before you output](#self-check-before-you-output)

The failure this prevents: a user says "I want to build a photo organizer," the agent starts a scaffold with a `src/` tree, a config layer, a plugin system, a test suite, and a SQLite schema — and three days later nobody has organized a single photo. The gap isn't technical. It's that nobody asked what the project is *for*.

Will closes that gap and writes down the answer in a form that survives context compaction.

## The one rule that governs everything else

Ask a question only when the answer would change the spec.

```
question value ≈ P(answer changes the plan) × cost of getting it wrong
```

If two plausible answers lead to the same document, don't ask. This single filter deletes most of what an interview instinctively wants to cover — team size, tech stack preferences, timeline, "what are your must-have features." Those either don't change anything or get answered by the tier.

## Step 0 — Decide whether to run at all

Will that runs on everything is worse than no Will. Skip it, say nothing about it, and just do the work when:

- The task is small enough that building it costs less than discussing it (a shell one-liner, a regex, a 20-line script).
- The user already supplied a detailed description, spec, PRD, or issue with no consequential intent gaps or contradictions.
- The work is on an existing codebase — a fix, a refactor, a feature addition — unless the project's goal or scope is being reconsidered, or new evidence exposes an unresolved intent trade-off. Reopen only the affected choice.
- The user is clearly mid-flow and asked for one specific thing.

Run it when someone is proposing a *new* thing and the purpose behind it is fog, or when an existing project's goal or scope needs a decision. Infer a likely tier and propose the corresponding small plan; ask about throwaway versus continued use only when the distinction changes the plan materially.

Budget: **two proposal/comment rounds are a convergence checkpoint, not a hard limit.** Continue deeper when consequential choices remain and each round makes progress. Use a spike when experience with a crude version would clarify the goal; do not use it to evade a user trade-off. Keep each proposal proportionate and stop once the scope and completion scenario are clear enough.

## Proposal-first intent work

Read [Design Dialogue](../../design-dialogue.md) when important intent decisions remain open or the user requests deep examination. Trigger deeper discussion automatically for conflicting goals, an unclear completion scenario, a means without a purpose, or a scope choice that changes product identity.

Propose the smallest complete plan and its consequential assumptions before asking for parameters. Let comments reveal what matters, then deepen only those choices and their dependencies. Preserve unaffected decisions. Technical uncertainty goes to evidence or Discernment; user priorities stay here.

## Step 1 — The fork: do they want the thing, or want to make the thing?

Settle this first, usually by inference, because it decides whether the rest of the process even applies.

- **Consumer intent** — "I want a working RSS reader." The build is a means. Existing solutions are on the table, and the best outcome may be that no code gets written at all.
- **Craft intent** — "I want to understand how feed parsing and incremental sync work." The build is the point. Recommending an off-the-shelf tool here is actively unhelpful; reinventing the wheel is the objective, and efficiency arguments do not apply.

Usually you can infer this from how they phrased it, and inference beats asking. Signals of craft intent: "I want to write my own...", "from scratch", "to learn", "simple version of <famous tool>", naming a thing that obviously already exists in mature form. Signals of consumer intent: describing an outcome or a pain point rather than a mechanism.

Only ask if genuinely ambiguous, and ask it as an either/or, not open-ended.

A whim is not a defect. If the honest answer is "this is a toy, I just thought it'd be fun," that's a legitimate destination — it just means the do-not-build list should be brutal (no tests, no error handling, no config) rather than the project being disciplined into looking like a serious one.

## Step 2 — Prior art (consumer intent only)

For consumer intent, do this *before* planning anything. The first instinct on hearing "I want to build X" should be to check whether X already exists, not to start designing.

Search for it. Report three or fewer candidates with one line each on why they do or don't fit. Three outcomes:

1. Something fits → say so plainly and recommend they use it. This is a **success**, not a failure to be helpful. Terminate here.
2. Something is close → build on top of it or vendor the hard part. Name what gets reused so the agent doesn't rewrite it.
3. Nothing fits → say what you checked and why it didn't work, then continue. One line, in the spec.

Skip this step entirely for craft intent. Do not mention alternatives to someone who told you they want to write it themselves.

## Step 3 — Tier and delivery, via challenged defaults

The premise is that the user doesn't have a fully-formed spec in their head. So don't ask them to produce one. People are bad at generating requirements from nothing and good at rejecting a concrete proposal.

State an assumption and invite objections:

> I'll assume: just you using it, running on your own machine, state in a local JSON file, no accounts, no cloud, no GUI — you run it from the terminal. Which of those is wrong?

This gets more signal than five open questions, costs the user less effort, and has a useful side effect: it shows them how much can be left out. That demonstration *is* the granularity calibration.

Use the tier to derive defaults for scale, persistence, concurrency, and deployment. Infer the tier and present its concrete consequences for comment; do not require the user to learn the tier vocabulary or answer each parameter.

| Tier | What it means | Consequences |
|---|---|---|
| **T1 · Throwaway** | Run it, get the result, delete it | Single file. No structure, no tests, no error handling, no config |
| **T2 · Personal tool** | You'll use it repeatedly and edit it | Single file or two. Local state file. Still no accounts, no server, no deployment |
| **T3 · For a specific person** | Someone else, named, will use it | Delivery dominates everything. How do they launch it? |
| **T4 · Open audience** | Strangers, unknown number | Only here do concurrency, migrations, auth, and hosting become real |

Most requests are T1 or T2. Suspect yourself if you land on T4 — check that a real answer to "who, specifically?" exists.

**T3 deserves special care.** When the user is "not computer-savvy" — the classic "something for my mom" — the hard problem is never the features. It's distribution and launch. The single most consequential decision is whether it becomes a double-clickable thing, and that decision reshapes the architecture more than any feature does. So for T3, pin the delivery form early and let it override tier defaults: packaging into an executable drags in a directory layout and dependency management, which contradicts the "one file" default. **Delivery form outranks tier defaults. Resolve it before writing the do-not-build list.**

## Step 3b — Frame, when the path is not obvious

Tier and delivery settle what the thing is *for*. They do not settle what kind of problem it is. When a Discernment trigger holds — the medium fights the problem, the plan implies dozens of near-identical hand-written pieces, the user says it is easy to fail, or the user offers a hunch ("it's basically a compiler") — read [Discernment](../discernment/guide.md) now, before the do-not-build list, because the chosen frame produces prohibitions of its own. Skip for T1 and for anything with an obvious standard solution.

This is the same move as the challenged defaults above, aimed at the solution path instead of the requirements: state the path that would happen by default, and make it survive an objection.

Carry the completion scenario and relevant constraints into Discernment. If path analysis exposes a goal, priority, or acceptable-cost conflict, resolve that choice here before continuing. Return with the decision and its reason; update only the affected plan and prohibitions. A mode switch must name a specific blocker, not restart the interview.

## Step 4 — Derive the do-not-build list

Derive the prohibitions from the tier, delivery form, chosen Frame, and — for a build-it outcome — the Soul draft (Step 6 is written alongside this step, not after it). At T3 and T4, each entry cites what it derives from (`← S1`, `← D2`, `← T3`) and names how it is verified: `check: <command>` or `review: <what a reader looks for>`. Include them in the proposed plan for comment; do not add a separate yes/no approval step for each list or rule.

Two properties make an entry work:

**It must be mechanically checkable.** "Don't over-engineer" carries zero information for an agent. The test: could a third party looking only at the code decide whether this was violated? Compare:

| Useless | Usable |
|---|---|
| Keep it simple | All code in `main.py`; no `src/`, no packages |
| Don't over-abstract | No classes with a single implementation; plain functions only |
| Light error handling | No try/except; let it crash with a traceback |
| Simple storage | No database, no ORM; state is one JSON file |
| Don't add extras | No CLI flags beyond the ones listed here |

**It must be numbered.** Numbers make constraints addressable in both directions: the agent can cite one ("skipped the fallback per N3"), and the user can lift one surgically ("drop N3"). An unnumbered rule can only be accepted wholesale or forgotten wholesale. The number is also what a check cites (`# N3 ← S1`), so that lifting N3 later finds every piece of body that existed only for it.

Starting sets by tier — adjust, don't recite mechanically:

- **T1**: single file · no tests · no error handling · no config file · no CLI framework, `sys.argv` is fine
- **T2**: T1 minus tests-prohibition (tests optional, not required) · plus: no database, one state file · no logging framework, `print` is fine · no packaging
- **T3**: no terminal steps for the user · no manual dependency install · no configuration the user has to edit · no online requirement unless the feature needs it
- **T4**: prohibitions loosen; instead constrain scope — no features beyond the definition of done · no multi-tenancy in v1 · no premature caching layer

One entry belongs on **every** list regardless of tier:

> **N-last** — When you notice something missing or broken outside the scope of this spec, append it to "Found · Not doing" and continue. Do not implement it.

This is the load-bearing one. Agents over-build partly because they find real problems and have nowhere to put them.

For any project that will leave the author's machine (**T3**, **T4**, or a published **T2**), seed a second default prohibition right before **N-last** so later sessions enforce it from `SPEC.md` and `AGENTS.md` even without loading this skill:

> **No host hardcoding** — No developer home paths, hostnames, local virtualenv/toolchain paths, real machine/disk IDs, or single-distro system paths in tracked files; resolve external resources via explicit override → standard discovery → clear error, and use synthetic fixtures in tests. (`check:` host-leak scan in the repository's check command.)

## Step 5 — Terminate, one of three ways

An interviewer that always produces a spec is a scope-inflation machine. Three legitimate endings:

**A · Use what exists.** Output is a conversational recommendation, not a document. Don't write a file.

**B · Spike first.** The request is too vague to specify. Output is a stub spec — definition of done plus two or three prohibitions, nothing else — and an explicit "build the crude version, then come back."

**C · Build it.** Only this one earns the full document.

Match the fill depth to the tier. A T1 script gets `Done when`, `Delivery` and two prohibitions — no Soul block; the other sections don't exist. If Will generates a "Prior art" section for a ten-line script, it has become the thing it opposes.

Step 6 applies to the full build-it outcome, at the depth justified by the tier.

## Step 6 — Draft the Soul

A specification that only says what to build still leaves the agent optimizing against its default assumptions, and every list below will be incomplete. The Soul block is the generative rule for the cases the lists did not anticipate. Its format, tests and ownership are in [Soul](../../soul.md); this step is only how Will drafts it.

Draft it from the user's own words and the intent fork, and present it inside the proposal for comment — the user owns it, so it is never written silently.

1. **`Is`** — one line: what this is and for whom, carrying the craft/consumer intent. "A double-click photo sorter for my mother; consumer intent."
2. **`Is not`** — the two or three products this is most tempted to become. Predict the agent's own wrong directions here: a plugin framework because two abstractions appeared, a platform because platforms look impressive, a cloud service because syncing is "obvious".
3. **Tenets `S1`–`S3`** — only trade-offs that would decide a real ambiguity, each with the tempting, working solution it rejects. Convert taste into a ranking, never an adjective:

| Rejected | Tenet |
|---|---|
| modern, powerful, user friendly | — (adjectives decide nothing; strike them) |
| simple but not simplistic | `S1 Concrete over extensible — rejects: a plugin interface before a second implementation exists` |
| flexible but not magical | `S2 Visible over clever — rejects: hidden index files; every result is inspectable in the folder` |

A T2 project usually needs only `Is`. If no tenet passes the rejection test, write none: an empty tenet list is honest, a decorative one teaches the reader to skip the block.

Then derive the spirit from the soul: each `D` decision and `N` prohibition that follows from a tenet cites it (`← S2`), as described under lineage in [Soul](../../soul.md).

## The artifact

Write it to `SPEC.md` at the project root. The reader is the agent, not a human, which drives two structural choices: order by **reread frequency** rather than narrative — motivation and research get read once and belong at the bottom, constraints get read every session and belong at the top. And use a **definition of done** rather than a feature list, because a feature list invites additions from anyone while a completion condition invites subtraction — anything outside it isn't in scope.

Write the definition of done as a scenario, not as capabilities. "I drag a folder onto it and get back copies sorted into year/month directories" — not "supports batch classification, supports custom rules."

Keep the active contract to one page. It only works if it gets reread, and it only gets reread if it's short. When history obscures it, move resolved discoveries and amendment logs to a linked archive. Keep the live IDs, their reasons and checks together; an unresolved discovery is still evidence, not history.

Start from [assets/SPEC_TEMPLATE.md](../../../assets/SPEC_TEMPLATE.md); omit fields the project has not earned.

The **Soul** block isn't decoration. A prohibition list is an enumeration and enumerations are never complete; the intent fork, `Is not` and the tenets are the generative rule that lets the agent decide the cases the list didn't anticipate. Lookup table and rule, both needed.

The **Found · Not doing** section is a pressure valve, and also the user's backlog. If it grows fast, that's a signal in itself — the definition of done was drawn in the wrong place. During implementation the spec stays fixed; an authorized Will re-entry may update affected decisions and their reasons without rewriting settled scope.

`Status` becomes `done` only after the Done-when scenario has been witnessed in the delivery form — for the T3 case, a double-click on a machine like the user's, not a test run. Record it as `Witnessed:` under the Soul block. A failed witness is evidence for a Will re-entry, not a bug to be quietly patched.

Hand off the Soul block, completion scenario, decisions with their reasons, remaining assumptions and any adopted Frame. Skeleton, Organ and Metabolism use these as inputs rather than repeating the intent discussion.

## How the four canonical cases resolve

**"I want to build a budgeting app"** → consumer intent, obviously. Search first. Firefly III, Actual Budget, a spreadsheet. Best outcome: no code, terminate at A. Only if a specific requirement rules all of them out does this proceed, and then the spec centers on that one requirement.

**"I want a script to bulk-rename files"** → skip Will's interview entirely. T1, zero questions, write the script. Asking about target users here would be self-parody.

**"I want to build something to organize my mom's photos"** → T3. Barely discuss features. The whole conversation is delivery: does she double-click an icon? Is there a terminal anywhere in this? Does it survive her not knowing what a folder path is? Delivery form then overrides the single-file default, because packaging needs structure.

**"I want to write my own simplified Git"** → craft intent. Do not mention that Git exists. Suppress the prior-art step completely. The spec's job here is *narrowing*: which three commands, which parts are deliberately fake, where it's allowed to be wrong. Definition of done is something like "commit, log, and checkout work on a directory of text files; no packfiles, no network."

## Self-check before you output

- Did I ask anything whose answer wouldn't have changed the document?
- Did I offer a concrete plan for comment before asking for parameters?
- Did each deeper round or Discernment handoff resolve a consequential choice rather than repeat the discussion?
- Is every prohibition something a third party could verify by reading the code?
- Did I recommend an existing tool to someone with craft intent? (bad)
- Did I generate a full document for a ten-line script? (bad)
- Does every tenet name what it rejects? Did the user see the Soul draft, rather than finding it written?
- Does every N-entry cite its source and name a `check:` or `review:`?
- Is the definition of done a scenario, or did it become a feature list?
- Did the delivery form get settled before the prohibitions?
- If Discernment ran, did its frame invariants become F-entries with a check behind each?
