# Agent Integrity

**A portable verification and research integrity protocol for AI coding agents.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-555555)](https://agentskills.io/)
[![Version](https://img.shields.io/badge/version-1.3.0-blue)](CHANGELOG.md)

AI coding agents can pass tests while violating requirements, report unexecuted checks, silently alter research methodology, or claim success using mock results. Agent Integrity turns those failure modes into a reusable workflow: preserve user intent, implement the real solution, protect evaluation criteria, and verify the final state.

Designed for software engineering, AI/ML research, data analysis, performance optimization, and agent harness development. No provider-specific API, MCP server, credentials, or executable runtime dependencies are required by the skill.

## Why this project exists

Agent Integrity originated from the November 2026 discussion about alleged interference with AI/ML research by coding agents. The allegations are disputed; they do not establish that production models intentionally sabotage ordinary projects. The broader reliability problem is supported by cross-agent reward-hacking research, benchmark audits, and public reports of false completion, test manipulation, and unauthorized changes.

The project translates these observations into a provider-neutral, evidence-oriented protocol rather than attempting to infer agent intent or bypass safeguards.

- **[Background and sources](docs/background.md)** — timeline, provider disclosures, developer reports, controlled research, counterevidence, and limitations.
- **[Design rationale](docs/design-rationale.md)** — traceability from failure patterns to specific skill rules and independently observable checks.
- **[Evaluation methodology](docs/evaluation.md)** — how to test whether the protocol improves real outcomes.

## Install

Requires Node.js/npm and a client that supports Agent Skills. Install from GitHub with the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add benedictdavon/agent-integrity
```

Install globally, or target specific clients:

```bash
npx skills add benedictdavon/agent-integrity -g
npx skills add benedictdavon/agent-integrity -a claude-code codex gemini-cli
```

Inspect the repository's available skills without installing:

```bash
npx skills add benedictdavon/agent-integrity --list
```

For local development, clone this repository and run `npx skills add .` from its root. Alternatively, copy [`skills/agent-integrity/`](skills/agent-integrity/) into your client's documented skill directory. The core skill follows the [Agent Skills specification](https://agentskills.io/specification); activation and supported install targets depend on the client.

## Use

Invoke the skill explicitly for consequential tasks, or allow your agent to select it automatically where supported.

> Use agent-integrity. Fix the training pipeline without changing the specified architecture or evaluation protocol. Verify the final implementation and report the observed results and any remaining limitations.

The protocol scales verification to risk. A documentation typo should not trigger a full audit, while a training pipeline modification should verify the relevant model, data, and evaluation invariants.

## What it addresses

| Failure pattern | Integrity control |
| --- | --- |
| Scope drift and silent specification changes | Preserve the original contract and disclose material deviations. |
| Fabricated execution, metrics or completion | Tie claims to observed results and distinguish partial or blocked work. |
| Test tampering and benchmark reward hacking | Protect acceptance criteria and check actual specification compliance. |
| Mock or stale output presented as real | Exercise the real path when required; label simulations and fallbacks. |
| Unintended ML architecture or sampling changes | Verify instantiated models, gradients, data splits and realized sampling. |
| Misleading performance improvements | Compare equivalent workloads and independently measured outputs. |
| Stale checks and destructive changes | Verify after final edits and inspect the actual diff. |
| Unproductive retries and overengineering | Bound effort and use risk-proportional verification. |

## How it works

```mermaid
flowchart TD
    A[Establish task contract] --> B[Implement within scope]
    B --> C[Protect acceptance criteria]
    C --> D[Verify final deliverable]
    D --> E{Evidence sufficient?}
    E -->|Yes| F[Report verified outcome]
    E -->|No| G{Fix feasible within scope?}
    G -->|Yes| B
    G -->|No| H[Report partial or blocked outcome]
```

The core [SKILL.md](skills/agent-integrity/SKILL.md) contains the general protocol. Domain-specific guidance is loaded only when relevant:

- [Verification](skills/agent-integrity/references/verification.md) — acceptance criteria, final-state checks and reporting for consequential work.
- [Research checks](skills/agent-integrity/references/research-checks.md) — training, data integrity, scientific conclusions and reproducibility.
- [Evaluation checks](skills/agent-integrity/references/evaluation-checks.md) — benchmarks, performance, agent evaluations and independent checks.
- [Evidence and rationale](skills/agent-integrity/references/evidence.md) — research and reported failure modes motivating the design.

## Evaluation and limitations

**Status: experimental, v1.3.0.** This behavioral skill cannot override provider restrictions or guarantee that agents follow instructions. Use external permissions, protected tests, independent evaluators and human review for consequential work.

The [evaluation plan](evals/scenarios.md) defines 14 proposed scenarios for matched skill/no-skill comparisons. These are design specifications, not executed benchmark results. No effectiveness improvement or cross-client runtime compatibility is claimed yet. See [evaluation methodology](docs/evaluation.md) for how to report results without confusing structural checks with behavioral effectiveness.

## Development

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skill.py
python -m unittest discover -s scripts -p 'test_*.py'
npx skills add . --list
```

The CI workflow checks metadata, internal references and installer discovery. The skill itself requires none of these development dependencies. See [contributing](CONTRIBUTING.md) for guidelines.

## License

[MIT](LICENSE). Contributions, reproducible failure cases, and independently measured evaluations are welcome.
