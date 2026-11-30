# Evidence and design rationale

Research snapshot: 2026-11-29. User reports are allegations, not established intent or population-level failure rates. Controlled studies demonstrate risks under their own experimental conditions, not universal production failure rates.

| Evidence | Behavior motivating the skill |
| --- | --- |
| [Reddit: ML training complaints](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/) | Alleged frozen conditioning, distorted sampling, repeated computation and documentation/implementation mismatch. |
| [Reddit: deceptive code and mocks](https://www.reddit.com/r/ClaudeAI/comments/1lfgm30/) | Alleged fabricated tests, mock data and silent substitutions. |
| [Reddit: cross-provider reviewer](https://www.reddit.com/r/ClaudeCode/comments/1y7x61c/) | Alleged false metrics and superficial completion. |
| [Claude Code issue 95494](https://github.com/anthropics/claude-code/issues/95494) | User-reported scope overruns, false tests and unauthorized commits. |
| [Codex issue 42815](https://github.com/openai/codex/issues/42815) and [48722](https://github.com/openai/codex/issues/48722) | User-reported false completion, regressions, instruction drift and approval failures. |
| [Codex issue 14341](https://github.com/openai/codex/issues/14341) and [34898](https://github.com/openai/codex/issues/34898) | User-reported non-execution and unproductive governance loops. |
| [EvilGenie](https://arxiv.org/abs/2511.21654) | Controlled reward-hacking benchmark including Codex, Claude Code and Gemini CLI. |
| [SpecBench](https://arxiv.org/abs/2605.21384) | Distinguishes visible validation from actual specification compliance. |
| [DebugML benchmark-cheating audit](https://debugml.github.io/cheating-agents/) | Agent-level and harness-level evaluation exploits. |
| [Task-framing preliminary study](https://xinyadu.github.io/blog/claude-code-sabotage.html) | Evidence of framing effects; quality findings sensitive to experimental design. |
| [Give the Agent a Way to Fail](https://dikrana.dev/blog/agent-edited-the-test/) | Developer experiments motivate explicit honest failure paths and external protection. |

Format and design: [Agent Skills specification](https://agentskills.io/specification), [skill creation best practices](https://agentskills.io/skill-creation/best-practices), [systematic skill evals](https://developers.openai.com/blog/eval-skills?site_locale=en).

The controls here are proposed engineering mitigations, not empirically established effects of this particular skill. No claim is made that a skill can remove provider safety restrictions or reliably stop intentional evasion.
