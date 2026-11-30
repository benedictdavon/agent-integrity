# Contributing

Contributions should improve measurable correctness and integrity without introducing unnecessary agent overhead. Keep the core protocol provider-neutral and put specialized instructions in references. Do not add a provider dependency or executable component without a clear justification.

For a failure report, include the agent/model/version, task, sanitized reproduction, expected behavior, actual behavior, and independently verifiable evidence. Do not include credentials, proprietary code, or confidential logs. Describe observed behavior without attributing intent unless supported by evidence.

For changes, run the validator and tests described in the README. If possible, include matched evaluations using identical tasks and budgets with and without the proposed change. Distinguish structural validation from behavioral evaluation. Disclose regressions, failures and limitations.
