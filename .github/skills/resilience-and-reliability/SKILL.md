# Resilience and Reliability Skill

## Purpose
Make calls to external and remote dependencies reliable without hiding failures or causing duplicate work.

## Evaluate
- Which dependency can fail?
- Is the operation idempotent?
- What is the acceptable latency?
- What should happen when the dependency is unavailable?
- Is there a fallback or degraded mode?
- Are there multiple application instances?

## Techniques
- Explicit timeouts for outbound calls.
- Bounded retries with backoff and jitter for transient failures.
- Circuit breakers for repeated dependency failures.
- Concurrency limits and bulkheads where contention is a risk.
- Rate limiting to protect dependencies.
- Cancellation propagation.
- Health and readiness checks that reflect meaningful dependencies.

Use the current .NET resilience APIs or Polly where appropriate. Inspect the target framework and existing package versions first.

## Important cautions
- Do not retry non-idempotent operations unless there is an idempotency strategy.
- Avoid retry storms and nested retry policies.
- Do not retry permanent failures such as most validation or authorization errors.
- A circuit breaker is not a substitute for good error handling.
- Do not hide failures behind endless retries.
- Define time budgets across the full request path.

## Verification
Test timeout, transient failure, permanent failure, cancellation, and recovery behavior where practical.
