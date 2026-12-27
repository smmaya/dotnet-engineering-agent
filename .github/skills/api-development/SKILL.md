---
name: api-development
description: Design, implement, and verify maintainable ASP.NET Core APIs and their HTTP contracts.
---

# API Development Skill

## Scope and related skills

This skill covers the ASP.NET Core HTTP boundary, endpoint design, API contracts, pipeline composition, and API-level verification.

- Use `api-security` for authentication, authorization, input-abuse protections, and security controls.
- Use `observability` for application-wide logging, metrics, tracing, and health signals.
- Use `api-gateway` only when a gateway or reverse proxy is part of the actual topology.

Do not duplicate these concerns or assume every API needs the same infrastructure.

## Before changing an API

Inspect the target framework and hosting model, endpoint style (controllers or Minimal APIs), middleware order, authentication and authorization setup, DTOs and serialization settings, error handling, OpenAPI configuration, tests, and deployment topology. Follow existing project conventions unless they are unsafe or the task requires a change. Verify framework-specific APIs against the project's target version.

## HTTP behavior and contracts

- Use resource-oriented routes, HTTP methods, and status codes according to their semantics and the API's existing conventions.
- Define explicit request and response contracts. Do not expose persistence entities or internal domain types as public contracts by default.
- Validate and normalize untrusted input at the boundary. Apply limits to body size, collection size, string length, nesting, and other resource-consuming input appropriate to the endpoint.
- Use consistent response shapes and content types. Return only fields the caller is allowed to see.
- Bound collection endpoints with pagination and documented limits. Define deterministic ordering; validate filters and sort fields rather than passing arbitrary expressions through.
- Use conditional requests, concurrency tokens, or idempotency mechanisms when the resource and operation require them. Do not promise exactly-once behavior from ordinary HTTP retries.
- Propagate request cancellation to asynchronous I/O. Avoid unbounded work, synchronous blocking, and request handlers that outlive the request without an explicit background-work design.
- Preserve existing compatibility and serialization behavior. Treat public schema changes as compatibility decisions, not incidental refactors.

## Endpoint and application boundaries

- Keep controllers and endpoint handlers focused on HTTP concerns: bind input, invoke the application boundary, and map outcomes to HTTP responses.
- Put business rules in the existing application/domain layer, not in middleware or transport code.
- Use dependency injection and existing service lifetimes. Avoid service locator patterns and scoped-service capture.
- Do not add a layer, generic repository, or abstraction solely to wrap a controller or endpoint.

## Middleware, filters, and pipeline

- Use middleware for cross-cutting behavior that applies across requests or a broad pipeline boundary, such as exception handling, correlation, authentication, authorization, and rate limiting.
- Use endpoint filters or controller filters for behavior scoped to endpoint execution. Keep business decisions in application code.
- Prefer built-in ASP.NET Core middleware and hosting features over custom middleware when they meet the requirement.
- Configure middleware in the composition root. Order is significant: follow the requirements of the target framework and hosting model rather than copying a universal pipeline verbatim.
- Trust forwarded headers only from explicitly configured proxies or networks. Never treat arbitrary client-supplied forwarding headers as authoritative.
- Add custom middleware only for a clear cross-cutting requirement. Keep it small, test its ordering and short-circuit behavior, and avoid hiding endpoint-specific behavior in it.

## Errors and Problem Details

- Represent expected validation and business outcomes through the repository's established result or error pattern; do not use exceptions for normal control flow.
- Handle unexpected exceptions centrally at the HTTP boundary using the supported ASP.NET Core exception-handling mechanism for the target framework.
- Return consistent Problem Details responses (RFC 9457) where appropriate. Map known failures to deliberate status codes, such as validation, unauthenticated, forbidden, not found, conflict, throttled, and unavailable; do not turn every failure into `200` or expose internal exception text.
- Keep client-facing `title`, `detail`, and extensions safe. Do not return stack traces, SQL/provider messages, secrets, or sensitive identifiers. Include a trace/correlation identifier when it helps support without disclosing sensitive data.
- Do not add broad catches that swallow errors or duplicate exception mapping at endpoint, service, and middleware layers.
- Treat request-abort cancellation as cancellation, not automatically as an application failure. Log unexpected failures according to `observability`, and avoid logging the same exception at every layer.

## OpenAPI and API documentation

- Keep OpenAPI operations, schemas, status codes, authentication requirements, and examples aligned with actual behavior.
- Document limits, pagination, idempotency/concurrency behavior, and deprecation where clients need that contract.
- Use the repository's existing API-reference UI; add Scalar or another tool only when it serves a real need.
- Restrict interactive documentation in production according to the deployment and security requirements. Never publish secrets or sensitive example data.

## Compatibility and lifecycle

- Add API versioning only when there is a concrete compatibility and client-lifecycle need; do not introduce it by default.
- Make breaking changes deliberate. Define migration, deprecation, and removal expectations for independently deployed clients.
- Preserve existing API conventions and avoid silently renaming, removing, or changing the meaning of public fields.

## Verification

- Test status codes, response contracts, validation boundaries, error mappings, authorization integration points, pagination limits, and cancellation/failure behavior relevant to the change.
- Include integration tests at the HTTP boundary for behavior that unit tests cannot establish, such as middleware ordering, serialization, authentication, and Problem Details.
- Verify OpenAPI output and run the focused test/build commands for the affected projects. Report checks that could not be run.
