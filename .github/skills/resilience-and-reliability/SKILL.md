---
name: resilience-and-reliability
description: Design and verify bounded failure handling for .NET dependencies and background workflows without hiding failures or duplicating effects.
---

# Resilience and Reliability Skill

## Purpose
Keep important user and system workflows within defined reliability and latency expectations when dependencies fail, slow down, or recover. Resilience mechanisms do not make a dependency reliable by themselves and must not hide incorrect outcomes.

## Assess before adding mechanisms

- Identify the dependency, failure modes, ownership, traffic pattern, and effect on user-visible operations.
- Define the end-to-end latency budget, availability expectation, acceptable stale/degraded behavior, and recovery path.
- Determine whether the operation is idempotent, transactional, replayable, and safe to cancel or retry.
- Check existing framework, hosting, platform, and dependency-provided resilience before introducing another policy.
- Add mechanisms only for demonstrated risks. Every timeout, retry, queue, fallback, and breaker adds behavior that must be observable and tested.

## Timeouts, deadlines, and cancellation

- Set finite timeouts for remote operations based on the end-to-end budget. Leave time for downstream work, response handling, and cleanup.
- Propagate cancellation from the caller or host through dependency operations. Distinguish caller cancellation from a dependency timeout and handle each deliberately.
- Do not let retries exceed the caller's deadline or allow background work to continue without an explicit ownership/lifetime policy.
- Avoid global timeout values that are inappropriate for operations with different cost and latency requirements.

## Retries and idempotency

- Retry only failures likely to be transient and only when another attempt can reasonably succeed.
- Bound both attempt count and total elapsed retry time. Use backoff with jitter and respect dependency-provided retry guidance where appropriate.
- Retry at one deliberate layer. Avoid nested policies and retries at multiple service boundaries that multiply load and latency.
- Never retry validation, authentication, authorization, or other permanent failures as if they were transient.
- Retry reads or idempotent operations only when their semantics allow it. For state-changing operations, require an idempotency/deduplication strategy or a documented recovery/compensation path before retrying.
- Do not assume a timeout means the remote operation did not happen. The caller may have lost the response after the side effect committed.
- Avoid hedging or parallel duplicate requests unless the operation is safe to duplicate and the capacity/cost impact is understood.

## Circuit breakers, bulkheads, and overload

- Use a circuit breaker only when failing fast during sustained dependency failure protects the system or callers. Choose meaningful thresholds, open duration, and recovery behavior; a breaker is not a queue or a replacement for error handling.
- Bound concurrency and queued work where resource contention or dependency capacity is a risk. Prefer backpressure or clear load shedding over unbounded queues.
- Use bulkheads to isolate workloads only when resource isolation is meaningful and operationally supportable.
- Apply rate limits or concurrency limits at the boundary that can enforce the intended policy. Account for multiple instances if limits must be shared.
- Ensure rejected or shed work produces a clear, safe outcome and useful metrics rather than disappearing silently.

## Fallbacks and degraded operation

- Add a fallback only when it preserves acceptable semantics and the business owner understands stale, partial, or reduced functionality.
- Make degraded or cached results distinguishable where callers need to know their freshness or limitations. Respect user/tenant isolation and data sensitivity.
- Do not return empty collections, fabricated defaults, or success-shaped responses merely to suppress dependency failures.
- Define how the system returns to normal and how any deferred work is reconciled.

## Queues, messaging, and background work

- Treat message delivery as potentially duplicated or delayed unless the system guarantees otherwise. Make handlers idempotent or deduplicate effects.
- Acknowledge messages only after the required work is durably complete. Define retry limits, poison-message handling, dead-letter access, replay safety, and operator ownership.
- Use an outbox/inbox or equivalent consistency pattern when a database change and message publication must not diverge; adopt it only when the delivery guarantees justify its complexity.
- Bound queues and concurrency, propagate cancellation, and define graceful shutdown/drain behavior. Do not rely on in-memory fire-and-forget work for durable business operations.

## Health and observability

- Keep readiness and liveness semantics meaningful; a dependency outage should not automatically trigger process restart loops.
- Follow `observability` for logs, metrics, traces, alerting, and health-check exposure. Measure dependency latency/errors, timeout and retry counts, breaker state, queue depth/age, and rejected work with bounded-cardinality dimensions where relevant.
- Do not log secrets or sensitive payloads while diagnosing failures. Alert on user impact or actionable saturation, not every retry.

Use the current .NET resilience APIs or Polly only when appropriate for the repository's target framework and existing packages. Verify current APIs and behavior rather than assuming defaults.

## Verification

- Test timeout, caller cancellation, transient failure, permanent failure, retry exhaustion, duplicate delivery, dependency recovery, and degraded-mode behavior that apply to the design.
- Verify total elapsed time and retry amplification under failure, not only the successful path.
- Confirm failures remain visible to callers/operators and that retry/fallback behavior cannot duplicate unsafe side effects.
