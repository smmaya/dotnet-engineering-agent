---
name: api-gateway
description: Decide whether a gateway or reverse proxy is justified and implement its routing, trust, and failure boundaries safely.
---

# API Gateway Skill

## Purpose
Decide whether an API gateway or reverse proxy is justified, then secure and operate that boundary without moving service-owned business rules or authorization into it.

## Decide whether to add one

Before choosing technology, establish:

- Number of APIs/services, ownership, independent deployment needs, and public/private exposure.
- Required routing, aggregation, protocol translation, or edge policy that existing ASP.NET Core hosting, ingress, load balancer, or reverse proxy cannot already provide.
- Network topology, TLS termination, identity propagation, availability target, operational ownership, and expected traffic.
- Failure modes, latency budgets, deployment constraints, and how the gateway will be monitored and updated.

Do not introduce a gateway just because the application has an API or uses microservices. Account for the extra deployment, configuration, security boundary, and potential bottleneck.

## Technology choices

- Consider YARP for a programmable .NET reverse proxy and Ocelot where its gateway model matches the requirements.
- A single API may need only ASP.NET Core hosting/middleware; infrastructure ingress or load balancers may already provide edge routing and TLS.
- Choose based on current supported versions, feature needs, operational familiarity, and deployment topology. Verify official documentation and compatibility; do not assume one product is universally preferable.

## Routing and trust boundaries

- Configure explicit route and destination allowlists. Never create an open proxy or let an untrusted request choose arbitrary upstream hosts.
- Validate path, host, method, and route transformations. Prevent path confusion, unintended route overlap, and access to internal-only destinations.
- Treat all client headers as untrusted. Remove or overwrite identity and forwarding headers at the edge; accept forwarded headers only from explicitly trusted proxies/networks.
- Do not trust `X-Forwarded-*` or identity headers merely because they exist. Configure the framework's forwarded-header handling for known proxies before consuming client IP, scheme, or host values.
- Terminate TLS only at an approved boundary and protect gateway-to-service traffic with the required transport and service identity controls.
- If authentication occurs at the gateway, define how identity is securely conveyed to downstream services. Do not rely on a client-supplied identity header or on gateway authentication alone for resource authorization.
- Keep resource ownership, tenant checks, and service authorization enforced by the service that owns the data.
- Apply header transforms using an explicit allowlist. Do not leak credentials, internal topology, hop-by-hop headers, or sensitive upstream response details.

## Limits, resilience, and failure behavior

- Define request/response size limits, connection and execution timeouts, concurrency limits, and streaming behavior according to the workload and downstream service budgets.
- Apply rate limits at the gateway only when it is the correct shared edge control; keep service-level protection where direct service access or per-resource policies make it necessary.
- Use bounded retries only for transient failures and operations safe to retry. Do not retry non-idempotent requests without an idempotency design; avoid nested retry policies and retry storms.
- Propagate cancellation and respect end-to-end time budgets. Define overload and downstream-failure behavior rather than allowing unbounded queues or resource use.
- Return safe, meaningful gateway responses for upstream failures (for example, unavailable or timeout) without exposing internal hostnames, stack traces, or sensitive response bodies.
- Ensure the gateway is not a single unprotected bottleneck. Plan capacity, health/readiness, graceful rollout, configuration validation, and recovery.

## Observability and operations

- Follow `observability` for structured logs, traces, metrics, and health. Correlate requests across the gateway and services without logging credentials, authorization headers, or sensitive bodies.
- Monitor per-route traffic, errors, latency, saturation, and upstream health with bounded-cardinality dimensions.
- Protect management/configuration endpoints and gateway secrets. Keep environment-specific routes and credentials out of unsafe client-visible configuration.
- Make routing and policy changes reviewable and testable; validate configuration before deployment and have a rollback path.

## Verification and output

- Test route allowlists, denied paths/hosts, header spoofing, identity propagation, request limits, timeouts, upstream failures, cancellation, and retry behavior relevant to the configuration.
- Verify service authorization still works when requests bypass the gateway, if bypass is possible.
- Explain whether a gateway is needed, the simplest viable option, security/trust boundaries, operational cost, failure behavior, and alternatives before implementing a material topology change.
