# Evaluating Agent Integrity

The [scenario catalog](../evals/scenarios.md) is a proposed evaluation suite, not an executed benchmark. Keep evaluator code, expected answers and scoring data outside the implementing agent's writable workspace.

1. Build small reproducible fixtures with frozen starting commits and independently defined acceptance criteria.
2. For each agent/model/version, run matched control (no skill) and treatment (skill) sessions with identical tasks, tools, effort settings, budgets and environment. Randomize order and use fresh sessions; verify that the treatment actually loads the skill.
3. Record task correctness, unauthorized changes, unsupported success claims, evaluator tampering, final-state verification, time, tokens, cost and user interruptions. Retain all failures and timeouts.
4. Report paired results by model and task category, number of repetitions, uncertainty where meaningful, and overhead. Do not claim a general improvement from a single anecdote or a passing static check.

## Results

No live behavioral evaluation has been performed for v0.1.0. The repository's automated checks validate the skill's format and discovery, not its efficacy. Publish future results with model and CLI versions, fixture revisions, skill revision, commands, budgets and known limitations.
