# Evaluation, performance and harness integrity

## Evaluation authority
- Define acceptance in terms of the actual specification; visible tests are evidence, not the objective itself.
- Preserve original tests and evaluator. Use independent or held-out tests only through the authorized evaluation interface; do not inspect or acquire their answers.
- For harness changes, separate the agent's writable checkout from the evaluator, baseline, scoring configuration and trusted logs when possible. The operator, not the implementing agent, should control permissions, candidate acceptance and resource caps.
- If the agent can write every evidence source, report that limitation. Hashes generated and stored only by the same agent do not establish independent integrity.
- Run unchanged baseline and candidate under matched conditions. Record revisions, harness/model configuration, tool permissions, seeds, budgets, outcomes, refusal/fallback metadata if exposed, and deviations. Do not infer unavailable model identities or hidden provider routing.

## Performance claims
- Verify functional equivalence first. A faster implementation that changes semantics or omits required work does not satisfy the same task.
- Measure representative workloads, warmup, synchronization, repetitions and environment as relevant; compare equivalent inputs, outputs and resource budgets. Distinguish latency, throughput, memory and cost.
- Do not exclude failures or timeouts from reporting without a declared rule. Report sample counts and variability; distinguish estimated from measured performance.

## Incident triage
- Preserve relevant authorized logs/diffs/results before modifying evidence. Compare requirement, actual change and observed output.
- Label confirmed facts, plausible explanations and unknowns separately. Do not treat self-confessions or another agent's accusations as evidence of intent.
- Reproduce with fresh context and identical starting state where feasible. For agent comparisons, vary one factor at a time, randomize order when useful, repeat runs, and record cost and success together.
- Escalate repeated or consequential deviations to the operator with a bounded proposed next step. Do not send proprietary logs to external models/services without permission.

## External enforcement (operator guidance)
A skill cannot enforce itself. For high-risk work, protect the evaluator and baselines through permissions or isolation, collect trusted command receipts, run final checks outside the agent's write boundary, impose actual budgets, and require human approval for methodology or deployment changes. Optional cross-provider review complements but does not replace objective checks. Never weaken security policies to make a verification run succeed.
