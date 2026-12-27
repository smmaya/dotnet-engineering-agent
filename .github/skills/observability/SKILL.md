---
name: observability
description: Design secure, useful, and operable logging, metrics, traces, and health signals for .NET systems.
---

# Observability Skill

## Purpose
Make production behavior diagnosable and supportable with signals tied to real operational questions. Observability does not replace testing, security controls, or a defined incident response process.

## Decide what to observe

- Identify the system's operators, critical user journeys, dependencies, failure modes, and service objectives before adding telemetry.
- Choose signals that answer operational questions: what failed, who/what was affected at an appropriately safe level, where latency or saturation occurs, and whether the service is usable.
- Reuse the repository's existing provider, collector, and naming conventions. OpenTelemetry can provide vendor-neutral instrumentation when it fits the deployment; do not add packages without a collection and retention destination.

## Logs

- Prefer structured logs with stable event names and properties. Use consistent levels: expected client/business outcomes should not automatically be error-level events; reserve error/critical levels for failures that need investigation or intervention.
- Include useful operation, dependency, and trace context without logging raw request/response bodies by default.
- Log an exception once at the layer that handles or meaningfully reports it. Lower layers should add context only when useful; avoid duplicate exception logging and noisy success logs.
- Never log passwords, tokens, authorization headers, secrets, sensitive personal data, or unrestricted user-controlled payloads. Redact or omit sensitive values before they reach sinks.
- Treat user-supplied log fields as untrusted: avoid log injection, unreasonable field sizes, and uncontrolled cardinality.
- Define retention, access control, and deletion policies for log data. Do not use ordinary diagnostic logs as the sole tamper-resistant audit trail when audit requirements apply; use a distinct, access-controlled audit design.

## Metrics

- Measure request/job rates, errors, latency distributions, and resource/dependency saturation where operationally useful. Define units, names, and aggregation consistently.
- Use bounded dimensions such as service, operation, status class, and dependency. Never use raw user IDs, request IDs, full URLs, arbitrary input, or unbounded exception text as metric labels.
- Prefer histograms or distributions for latency when percentiles matter; do not infer tail latency from averages alone.
- Add business metrics only when they drive an operational or product decision and can be collected without exposing sensitive data.
- Account for metric cardinality, collection frequency, storage cost, and retention before adding new instruments.

## Traces and correlation

- Use distributed traces to diagnose request flow across services and dependencies when the system has meaningful distributed boundaries.
- Propagate supported trace context across process boundaries; validate or safely handle externally supplied context and never use trace IDs as identity or authorization.
- Add spans around useful operations and dependencies, not every trivial method. Use stable, low-cardinality span attributes.
- Avoid recording credentials, sensitive payloads, or high-cardinality user/input values in spans or baggage.
- Choose sampling based on diagnostic requirements, traffic, and cost. Preserve sufficient error/slow-request visibility without assuming every request must be retained.

## Health and readiness

- Distinguish liveness (whether the process should continue running) from readiness (whether it can serve its intended workload).
- Check only dependencies that materially determine readiness. Avoid making liveness fail because a recoverable downstream dependency is temporarily unavailable.
- Keep health checks bounded, non-mutating, and inexpensive. Avoid exposing detailed dependency state, internal addresses, credentials, or stack traces to public callers.
- Define probe behavior, timeouts, thresholds, and orchestration consequences. Confirm that health endpoints do not cause overload or restart loops.

## Alerting and operations

- Alert on actionable symptoms tied to user impact or service objectives; avoid alerting on every exception or transient blip.
- Provide dashboards and runbooks for critical services, dependencies, and deployment health. Assign ownership and define escalation/retention appropriate to the system.
- Secure telemetry transport and access. Review what data reaches external providers and any residency, privacy, retention, and cost requirements.
- Keep telemetry failures from taking down the application unless telemetry is itself a required business dependency. Bound buffering and avoid unbounded queues.
- Follow `api-security` and `configuration` for sensitive data, secrets, and deployment settings.

## Verification

- Verify logs, metrics, traces, and health responses in the actual configured pipeline; do not assume instrumentation reaches a useful backend.
- Test redaction and confirm sensitive values are absent from emitted telemetry.
- Check trace propagation, metric cardinality, health behavior during dependency failure, and telemetry behavior under load where relevant.
- Document which signals are collected, where they go, access/retention expectations, and what operators should do when an alert fires.
