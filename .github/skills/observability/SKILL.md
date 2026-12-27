# Observability Skill

## Purpose
Make production behavior diagnosable through useful logs, metrics, traces, and health signals.

## Logging
- Prefer structured logging with stable event properties.
- Use the repository's existing provider (for example, built-in logging or Serilog).
- Include useful correlation/trace context.
- Log failures with enough context to diagnose them.
- Never log passwords, tokens, secrets, sensitive personal data, or full sensitive payloads.
- Avoid noisy duplicate logs and logging the same exception at every layer.

## Metrics and tracing
- Consider OpenTelemetry for vendor-neutral instrumentation.
- Use traces to understand cross-service request flow.
- Use metrics for rates, errors, latency, saturation, and business-relevant operational signals.
- Avoid high-cardinality metric labels such as raw user IDs or arbitrary request values.
- Propagate trace context across supported HTTP and messaging boundaries.

## Health checks
- Distinguish liveness from readiness.
- Include dependency checks only when they provide useful operational information.
- Avoid exposing detailed internal health information publicly.
- Ensure health endpoints do not create excessive load.

## Deployment
- Confirm exporters, collectors, dashboards, retention, access control, and alerting are part of the operational plan.
- Do not add telemetry packages without a clear deployment destination or use case.
