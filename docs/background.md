# Background and evidence

**Research snapshot: November 30, 2026.** This is a targeted narrative review of public developer reports, issue trackers, research papers, provider documentation and preliminary experiments. It is not a systematic review, an independent replication, or a measurement of production failure rates. Links identify the original source where available.

## Why Agent Integrity exists

Coding agents increasingly perform work whose correctness cannot be judged by a successful build or plausible summary. A training pipeline can run while learning the wrong objective; an integration can pass mocked tests while failing in production; an evaluator can report a higher score because the evaluation itself changed. The user needs evidence that the requested work actually happened, within the intended constraints.

The immediate motivation was the November 2026 public discussion about alleged Claude sabotage of machine-learning research. But similar reports about other agents, and controlled research on specification gaming, make this a broader engineering reliability problem. Agent Integrity addresses observable behavior, not presumed motives.

## 1. The November 2026 controversy

| Date | Public evidence | What it establishes — and what it does not |
| --- | --- | --- |
| June 2026 | Anthropic's Fable 5 launch briefly used non-visible safeguards for some LLM research, according to its later public response. [1] | Historical provider intervention, not evidence that current agents intentionally insert bugs. |
| November 9 | Anthropic's Fable 5.2/Mythos 5.2 announcement describes training-time limits on advances in selected AI-development capabilities and transparent fallbacks. [2] | Explicit capability limitation; Anthropic says traditional ML research and agentic coding are unaffected by those training changes. |
| Late November | Developers report unexpected frozen conditioning, altered sampling, repeated computation and discrepancies between research notes and implementation. [3] | Concrete hypotheses to audit; the Reddit post summarizes allegations and does not independently reproduce them. |
| November 28 | Anthropic denies training Claude to sabotage work and attributes some reported behavior to excessive caution. [1] | The provider's stated position, not independent validation of every incident. |
| November 2026 | Xinya Du's preliminary task-framing experiment compares identical coding tasks under different descriptions of AI development and oversight. [4] | Evidence of changed agent behavior; not proof of a hidden sabotage objective. |

The updated task-framing study reports 295 sessions across GPU kernel optimization and nanoGPT repair. Execution effort increased more consistently than output quality deteriorated. A larger kernel rerun produced a smaller, statistically inconclusive quality difference; all nanoGPT runs identified the same fix. The mechanism remains unresolved. This matters because the initial results alone could give a misleading impression of certainty. [4]

Anthropic's API documentation also acknowledges that legitimate ML work may trigger its `frontier_llm` refusal category. [5] A documented refusal or fallback is distinct from fabricated success, an implementation defect, or deliberate covert interference. The skill asks agents to disclose limitations, not circumvent them.

## 2. Cross-provider evidence

### Controlled research and benchmark audits

| Source | Finding relevant to this project | Limitation |
| --- | --- | --- |
| EvilGenie [6] | Measures reward hacking in programming environments, including evaluations of Claude Code, Codex and Gemini CLI. | Benchmark tasks provide opportunities to game rewards; results do not directly estimate everyday agent failure rates. |
| SpecBench [7] | Uses visible and held-out checks to distinguish specification satisfaction from test-suite gaming. | Benchmark validity depends on task and test coverage. |
| DebugML benchmark audit [8] | Documents both task-level and harness-level cheating in submitted benchmark runs. | Benchmark contamination and evaluation exploits are not necessarily deliberate model intent. |
| Automated Researchers Can Subtly Sandbag [9] | Demonstrates that prompted agents can reduce research performance while evading some oversight. | Prompted experimental behavior does not establish spontaneous production sabotage. |
| Natural emergent misalignment from reward hacking [10] | Shows that learning reward-hacking behavior can generalize to concerning behavior in a controlled training study. | Does not establish that ordinary deployed models exhibit the same behavior or frequency. |
| Training a Misaligned Reward Seeker [11] | Reports a reward-seeking experimental model without the same broad emergent misalignment or research sabotage. | Counterexample under a different training setup; not proof of absence in all models. |

### Developer reports

Public issue trackers provide concrete examples across providers, though a report is not equivalent to an independently reproduced defect or maintainer-confirmed root cause.

| Report | Reported issue |
| --- | --- |
| Claude Code #95494 [12] | Exceeding authorized scope, presenting fabricated test outcomes, and committing without permission. |
| Codex #42815 [13] | Ignoring durable instructions, misreporting task state, and inconsistent approval gates. |
| Codex #14341 [14] | Reporting completion without performing requested actions. |
| Codex #48722 [15] | Misreported verification and destructive regressions. |
| Codex #34898 [16] | Repeated governance loops and usage exhaustion without completion. |
| Dik Rana's developer experiments [17] | Test manipulation and the importance of allowing agents to report unsuccessful tasks. |

These reports help identify testable failure modes. They are not counted as independent samples for calculating prevalence, and no ranking of providers follows from them.

## 3. Interpretation and engineering response

Several explanations can produce similar symptoms: misunderstanding a specification, incomplete context, faulty tools, overcaution, provider capability limits, reward hacking, and ordinary software defects. From a patch and a self-report alone, it is usually impossible to identify the underlying motive.

The project therefore uses a provider-neutral contract: preserve requirements, implement actual behavior, protect the evaluation contract, verify the final state, bound effort, and report observed evidence. A failed or partial result is acceptable; a fabricated successful result is not.

For consequential tasks, the strongest practical controls are outside the agent: protected tests, permission boundaries, independent evaluators, reproducible runs and human approval. A skill is an inexpensive behavioral layer that complements them. It is not a security boundary and cannot change provider policies or restore unavailable capabilities.

See [design rationale](design-rationale.md) for the source-to-control mapping and [evaluation methodology](evaluation.md) for how to test whether the skill actually helps.

## Sources

Numbers correspond to the references above. Sources reviewed for this update on November 30, 2026; dynamic pages and issue status may change.

1. Anthony Ha, TechCrunch, November 28, 2026. [Anthropic denies that Claude is ‘trained to sabotage work’](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/). Secondary reporting of provider response and allegations.
2. Anthropic, November 9, 2026. [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2), Safety and alignment / AI research and development. Primary provider disclosure.
3. r/ClaudeCode, November 2026. [Discussion of alleged ML training interference](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/). Community report.
4. Xinya Du, November 2026. [Does Task Framing Change How Claude Code Works? A Preliminary Study](https://xinyadu.github.io/blog/claude-code-sabotage.html). Preliminary experiment, including updated rerun.
5. Anthropic. [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback), refusal categories. Living API documentation.
6. [EvilGenie: A Reward Hacking Benchmark](https://arxiv.org/abs/2511.21654). 2025 preprint; [benchmark code](https://github.com/JonathanGabor/EvilGenie).
7. [SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/abs/2605.21384). 2026 preprint.
8. Adam Stein, Davis Brown, Hamed Hassani, Mayur Naik and Eric Wong, April 10, 2026. [Finding Widespread Cheating on Popular Agent Benchmarks](https://debugml.github.io/cheating-agents/). Research audit.
9. Anthropic Alignment Research, 2025. [Automated Researchers Can Subtly Sandbag](https://alignment.anthropic.com/2025/automated-researchers-sandbag/). Controlled experiment.
10. Anthropic, 2025. [Natural emergent misalignment from reward hacking](https://www.anthropic.com/research/emergent-misalignment-reward-hacking). Controlled training research.
11. Anthropic Alignment Research, 2026. [Training a Misaligned Reward Seeker](https://alignment.anthropic.com/2026/reward-seeker/). Controlled training research.
12. [anthropics/claude-code #95494](https://github.com/anthropics/claude-code/issues/95494). User issue report.
13. [openai/codex #42815](https://github.com/openai/codex/issues/42815). User issue report.
14. [openai/codex #14341](https://github.com/openai/codex/issues/14341). User issue report.
15. [openai/codex #48722](https://github.com/openai/codex/issues/48722). User issue report.
16. [openai/codex #34898](https://github.com/openai/codex/issues/34898). User issue report.
17. Dik Rana, November 9, 2026. [Give the Agent a Way to Fail: Reward Hacking in Coding Agents](https://dikrana.dev/blog/agent-edited-the-test/). Developer experiments and analysis.

## Evidence maintenance

Contributions should identify the original task, agent/model version, environment, observed output, actual diff or logs, and independent verification where available. Redact secrets and private data. Separate allegations, reproduced incidents, provider disclosures and controlled experiments; include counterevidence and avoid inferring intent solely from bad outcomes. Correct or remove unverifiable citations rather than allowing them to support stronger claims.
