# Design Dialogue

Use this as a shared mechanism inside the active mode, not a mode of its own. Start with a concrete proposal the user can comment on; deepen only the decisions that materially change the work.

## Trigger and depth

- In **Will**, deepen automatically when goals conflict, the completion scenario is unclear, the request names a means without a settled purpose, or a scope choice changes the product's identity.
- In **Discernment**, deepen automatically when a path depends on a fragile assumption, competing framings imply different user trade-offs, or a hunch breaks at a consequential constraint. Entering Discernment alone does not require a user interview; investigate technical questions yourself.
- An explicit request to "grill me", stress-test a plan, or examine assumptions permits deeper discussion within the agreed scope. Keep the proposal-first interaction unless the user requests another format.
- In **Skeleton**, **Organ** and **Metabolism**, consume settled decisions. Resolve a newly exposed local trade-off narrowly; return to Will or Discernment only when new evidence calls intent or the solution path into question. Make cheap, reversible implementation choices yourself within the existing contract.

Judge importance by what a different answer changes: scope, externally visible behavior, a public contract, ownership, the solution path, or expensive rework. Do not reopen a decision because another implementation is imaginable.

## Proposal-first loop

1. **Find facts and settled decisions.** Read relevant code, specifications, constraints, and available evidence. Separate retrieved facts, user decisions, open trade-offs, and hypotheses needing an experiment. Never ask the user for information you can retrieve.
2. **Propose the smallest complete plan.** State the intended behavior or completion scenario, the recommended path and its main cost, and consequential assumptions. Highlight at most three important trade-offs at a time. A small task may need only a few sentences; do not hide a questionnaire inside a long proposal.
3. **Let the user comment or modify.** Offer a concrete default to react to rather than requiring answers to every parameter. Ask a focused question before proposing only when a missing decision would send the plan in substantially different directions and getting it wrong is costly. Attach a recommendation and its trade-off to any question.
4. **Update affected decisions and their dependents.** Explain what the comment changed and what follows from it. Preserve unaffected decisions. Show the delta during iteration; present a coherent final version at handoff.
5. **Continue only for consequential unresolved choices.** Work on decisions whose prerequisites are settled. Batch a few independent issues; defer dependent ones until their upstream choice is resolved. Explore why a constraint matters, where goals conflict, and what cost is acceptable instead of asking more low-impact questions.

Treat each comment as a change to the decision dependencies, not as a reason to restart the interview. Depth means tracing a decisive choice to its consequences; it does not mean covering every possible branch.

## Discuss preferences; test hypotheses

Use discussion for priorities, acceptable compromises, intended behavior, and conflicting goals. Use inspection or an experiment for feasibility, compatibility, performance, and other empirical claims.

Before a probe, state which result eliminates which path. Use a Will spike to make a vague outcome concrete enough for the user to assess. Do not ask the user to guess a technical answer, call an experiment a decision, or substitute a prototype for an unresolved preference.

For example: when a required offline path cannot yet meet the expected quality, test the quality first. If it falls short, bring back the concrete choice between lower quality, a narrower capability, and changing the offline requirement. Do not silently relax the goal.

## Will and Discernment handoffs

- **Will → Discernment:** the goal is clear enough, but choosing a viable path changes what can be promised. Carry the completion scenario and relevant constraints.
- **Discernment → Will:** examining the path exposes an unresolved goal, priority, scope, or acceptable cost. Carry the evidence and the exact trade-off; keep settled goals in force until the user changes them.
- **Return to the caller:** bring back the resolved choice, its reason, and only the downstream consequences. Do not rerun both guides from the beginning.

Every switch must name a specific blocking decision and what its answer changes. If another switch only repeats the same argument, inspect evidence, run a discriminating probe, or leave the preference explicitly pending. Do not oscillate for the sake of the workflow.

## Convergence and authorization

Treat Will's two-round and Discernment's one-round defaults as convergence checkpoints, not hard limits. Continue when consequential choices remain and the discussion is making progress, even without an explicit grilling request. If it is repeating itself, narrow the proposed scope or obtain evidence rather than asking the same question differently.

Finish when decisions affecting the current goal and path are resolved, and remaining unknowns are explicit assumptions, deferred scope, or experiments with a clear purpose. Do not wait for every imaginable detail to be specified. If a necessary user trade-off remains unresolved, keep dependent work pending and continue only independent authorized work.

Preserve authorization already given. A request to discuss a plan does not authorize implementation; a request to implement does not acquire an extra approval gate because this mechanism was loaded. Do not interpret silence as agreement or reopen authorization for settled work.

## Handoff into existing artifacts

Record the outcome at the depth justified by the task: goal and non-goals, completion scenario, consequential decision reasons, remaining assumptions or probes, and any adopted Frame, invariant, check, and oracle.

Use the active mode's existing artifact: Will's `SPEC.md` (including its Soul block), Discernment's Frame or change description, Skeleton's map and executable policy, Organ's types, transition functions and enumerating tests, or Metabolism's behavior/contract description and verification. Keep the decision reasons short enough to reread. Do not create a separate interview transcript or decision document by default, and do not write files for skipped modes.

Downstream work uses these decisions as inputs. Reopen only the affected choice when the user changes scope, new evidence invalidates a key assumption, or implementation shows the path cannot meet the contract. Give recorded decisions IDs and cite them downward (`D2 ← S1`), so that "update the affected decisions and their dependents" is a search, not a recollection.

The Soul block is the exception to agent-driven updates: discussion may expose that a tenet or `Is not` line no longer fits, but the agent only proposes the amendment with its evidence. The user changes the soul; see [Soul](soul.md).
