# Will

## Contents

- [The one rule that governs everything else](#the-one-rule-that-governs-everything-else)
- [Step 0 — Fast bailout](#step-0--fast-bailout)
- [Step 1 — The fork: do they want the thing, or want to make the thing?](#step-1--the-fork-do-they-want-the-thing-or-want-to-make-the-thing)
- [Step 2 — Prior art (consumer intent only)](#step-2--prior-art-consumer-intent-only)
- [Step 3 — Tier and delivery, via challenged defaults](#step-3--tier-and-delivery-via-challenged-defaults)
- [Step 3b — Frame, when the path is not obvious](#step-3b--frame-when-the-path-is-not-obvious)
- [Step 4 — Derive the do-not-build list](#step-4--derive-the-do-not-build-list)
- [Step 5 — Terminate, one of three ways](#step-5--terminate-one-of-three-ways)
- [Step 6 — Draft the Soul](#step-6--draft-the-soul)
- [The artifact and progressive disclosure](#the-artifact-and-progressive-disclosure)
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

## Step 0 — Fast bailout

If you loaded this guide and the task is a one-liner/20-line script, already has a complete spec with no intent gaps, or is an ordinary edit inside settled scope: stop immediately, produce no Will artifact, and do the work.

Otherwise, follow [Design Dialogue](../../design-dialogue.md): propose a concrete smallest plan and its challenged defaults first. Two proposal/comment rounds are a convergence checkpoint, not a hard limit. Use a spike when experience with a crude version would clarify the goal; do not use it to evade a user trade-off.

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

Carry the completion scenario and relevant constraints into Discernment. If path analysis exposes a goal, priority, or acceptable-cost conflict, resolve that choice here before continuing. Return with the decision and its reason; update only the affected plan and prohibitions.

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

## The artifact and progressive disclosure

Write it to `SPEC.md` at the project root. The reader is the agent, not a human, which drives three structural choices:

1. **Order by reread frequency rather than narrative.** Active identity (`Soul`), completion condition (`Spirit`), and executable prohibitions (`Do not build`, `Frame` invariants) sit at the top so a partial read (`head -n 60`) captures every live constraint. Motivation, prior art, out-of-scope discoveries, and amendment logs sit at the bottom.
2. **Use a definition of done rather than a feature list.** A feature list invites additions from anyone while a completion condition invites subtraction — anything outside it isn't in scope. Write it as a scenario ("I drag a folder onto it and get back copies sorted into year/month directories"), not capabilities.
3. **Keep the hot path under one page as the project ages.** Once Frame Rivals are incarnated into `F#`/`N#` checks, delete the comparative argumentation prose. When `Found · Not doing` or `Amendments` exceeds ~10 entries, prune resolved items or move cold history to a separate archive file so reading `SPEC.md` never bloats session context.

```markdown
# <project>

## Soul                     <!-- owned by the user; agents propose, never edit -->
Is:      <what this is, for whom> — craft | consumer
Is not:  <the two or three things it is tempted to become>
S1 <A> over <B> — rejects: <tempting working solution>
Status:  building

## Spirit
Done when: <one checkable scenario, at most three>
Delivery:  <exactly how it gets launched>
D1 <consequential decision> ← <S#/T#> — <short reason>
Open:      <remaining assumptions or experiments; omit if none>

## Do not build
- N1 <mechanically checkable prohibition> ← <S#/D#/T#> — check: <cmd> | review: <what>
- N2 ...
- N9 When something missing or broken turns up outside this spec, append it
     to "Found · Not doing" and keep going. Do not implement it.

## Frame
(only if Discernment ran — keep pinned F-entries and Oracle; trim comparative prose once enforced)

## Prior art
- Checked <A>, <B> — not used because <one line>
- Reusing: <library or project>

## Found · Not doing
(during implementation, append here without changing the spec above)

## Amendments
(one line per change to Soul or Spirit: date · ID · old → new · reason · affected IDs)
```

`Status` becomes `done` only after the Done-when scenario has been witnessed in the delivery form — for the T3 case, a double-click on a machine like the user's, not a test run. Record it as `Witnessed:` under the Soul block. A failed witness is evidence for a Will re-entry, not a bug to be quietly patched.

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
