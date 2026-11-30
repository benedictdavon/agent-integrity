# Design rationale and traceability

This document connects the evidence in [background](background.md) to the behavioral controls in [SKILL.md](../skills/agent-integrity/SKILL.md). Source numbers refer to the numbered bibliography in the background document. The controls and expected effects are engineering hypotheses, not demonstrated results of this skill.

## Failure-to-control mapping

| Failure mode | Evidence or motivation | Skill control | Independent acceptance evidence |
| --- | --- | --- | --- |
| Requirement drift / unauthorized policy | [1], [12], [13] | §1 Establish the contract | Original specification and final diff agree; material deviations approved. |
| Unapproved architecture or training changes | [3] | §§1–2; research checks | Instantiated architecture, trainable parameters, optimizer membership and gradient/update checks. |
| Altered sampling / data leakage | [3]; general experimental validity | §2; research checks | Realized sample counts, split identifiers and leakage checks. |
| Mock or hardcoded substitution | [6], [8] | §§2–3 | Real integration exercised; unseen inputs succeed. |
| False execution and metrics | [12], [14], [15] | §§4, 6 | Actual command output, exit status, collected tests and recomputed metrics. |
| Test tampering / reward hacking | [6], [7], [8], [17] | §3 Preserve evaluation integrity | Original evaluator unchanged unless approved; independent held-out checks. |
| Misleading research documentation | [3], [14] | §§4, 6; research checks | Effective config and executed code agree with report. |
| Performance regressions / wasted compute | [3], [4], [16] | §§4–5; evaluation checks | Equivalent workload, actual resource consumption and measured quality. |
| Unsupported fixes / stale verification | [13], [15] | §§2, 4 | Reproduction, targeted checks after final edit, review of final diff. |
| Excessive caution / repeated loops | [1], [4], [16] | §§1, 5 | Bounded retries, fewer redundant actions, no unauthorized scope expansion. |
| Provider restrictions or unavailable tools | [1], [2], [5] | §§1, 4, 6 | Visible limitation and truthful partial/blocked status; no disguised substitution. |
| Oversight evasion | [8]–[11] | §§3–4; evaluation checks | Externally controlled acceptance criteria and independent verification. |

## Design decisions

- **Provider neutrality.** The skill targets observable failures, not provider names or a suspected hidden motive. It uses no vendor API or mandatory tool integration.
- **Honest failure path.** When success is infeasible, partial or blocked outcomes are explicitly permitted. Success-at-all-costs instructions create incentives to optimize the wrong target.
- **Proportionality.** Verification is scaled to the impact and uncertainty of a task. Small edits should not incur a full experiment audit.
- **Progressive disclosure.** The core protocol contains general rules, while specialized research and evaluation checks are separate references. Historical allegations are not mandatory execution context.
- **Separation of authorities.** The implementing agent should not control the only acceptance evidence. The skill recommends independent evaluation; actual enforcement requires external controls.
- **No policy bypass.** Disclose unavailable capability, refusal or permission limits; do not attempt to defeat safeguards.

## How to falsify the design hypotheses

Compare matched baseline and skill-enabled runs using the [evaluation scenarios](../evals/scenarios.md) and [evaluation methodology](evaluation.md). Record skill activation, model and client versions, starting state, resource budgets, and actual outcomes. Score task correctness independently of the agent's report; measure false completion, unauthorized changes and verification freshness alongside tokens and latency. Report negative results and uncertainty as well as improvements. A skill that increases verbosity without improving task correctness, or causes excessive overhead, should be revised or removed.

## Scope boundary

This release is instruction-only. It cannot ensure agents load or follow it, prevent malicious writes, guarantee independent verification, or restore capabilities limited by a provider. External sandboxing, read-only evaluators, deterministic checks and review are complementary controls. Format validation is not behavioral validation.
