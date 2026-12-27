---
name: debugging-and-review
description: Diagnose .NET failures safely and produce evidence-based code reviews focused on consequential defects and risks.
---

# Debugging and Code Review Skill

## Debugging

1. Reproduce the issue or identify the strongest available failure evidence. Record the expected and observed behavior, environment, and reproduction conditions.
2. Inspect relevant code, recent changes, tests, configuration, and redacted logs/traces. Follow the actual data/control flow rather than inferring a cause from the exception message alone.
3. Separate confirmed facts from hypotheses. Form a small number of testable hypotheses and use the least disruptive check that distinguishes them.
4. Trace to the root cause, including boundary conditions, concurrency, service lifetime, dependency behavior, and configuration where relevant.
5. Make the smallest reliable correction. Do not mask the symptom with broad catches, retries, arbitrary delays, weakened validation, or success-shaped fallbacks.
6. Add or update a focused regression test when appropriate. Run relevant focused verification and compare results to the original failure.

### Production and data safety

- Treat production diagnosis as read-only unless a change is explicitly authorized. Do not run destructive migrations, cleanup, replay, or repair commands without approval and a recovery plan.
- Use only authorized, minimized, and redacted diagnostic data. Do not copy production secrets or sensitive records into tests, prompts, or local artifacts.
- Check whether proposed retries, restarts, replays, or feature changes can duplicate side effects or worsen an outage before recommending them.
- Do not claim a root cause when evidence only supports a hypothesis; state what additional evidence would confirm it.

## Code review

- Establish review scope first: inspect the requested diff and enough surrounding code, callers, tests, and configuration to understand behavior. Do not turn a focused review into an unrelated redesign.
- Prioritize correctness, data integrity, security boundaries, reliability, compatibility, and performance risks caused by the change.
- Check edge cases, authorization and ownership, input trust, nullability, exception handling, async/cancellation, resource/service lifetimes, concurrency, transactions, migrations, public contracts, configuration, sensitive logging, and meaningful test coverage as applicable.
- Consider operational and deployment effects, including resource limits, failure behavior, rollout/rollback, and backward compatibility.
- Report actionable defects, not personal style preferences. Do not infer a vulnerability or defect without evidence; distinguish confirmed findings from conditional risks.
- Do not make edits during a review-only request. If asked to fix findings, preserve the review scope and verify the corrections.

## Findings and reporting

- Order findings by impact and likelihood. Use the repository or requested severity scale; explain severity from concrete consequences, affected users/data, and exploitability where relevant.
- For each finding, provide a concise title, exact file/line or relevant location, triggering conditions, concrete impact, and a practical remediation.
- Include only findings with sufficient evidence. If an issue is uncertain, label it as a risk/hypothesis and state what would validate it rather than presenting it as a confirmed defect.
- Summarize important areas reviewed and verification actually performed. State untested paths, environmental limits, and residual uncertainty.
