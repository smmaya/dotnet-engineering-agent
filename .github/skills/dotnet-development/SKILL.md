---
name: dotnet-development
description: Implement secure, reliable, and maintainable C#/.NET code consistent with the repository's target framework and conventions.
---

# .NET Development Skill

## Purpose
Implement production-quality C# and .NET behavior without imposing patterns or dependencies that do not fit the repository.

## Inspect and fit the repository

- Follow the actual target framework, SDK, C# language version, nullable settings, analyzers, formatting, package versions, and existing architecture.
- Inspect nearby implementations and tests before adding a new pattern. Prefer supported framework APIs and existing project conventions.
- Keep changes cohesive and scoped. Do not upgrade frameworks, add packages, or refactor unrelated code without a concrete reason.
- Prefer straightforward, idiomatic C#. Use abstractions, interfaces, generics, and design patterns only when they clarify a real boundary, reuse, or test seam.
- Follow nullable annotations and compiler/analyzer feedback. Do not hide warnings with broad suppressions or unsafe casts instead of fixing their cause.
- Use immutable DTOs/value objects where they fit the contract; do not make every class a record or introduce immutability that conflicts with established behavior.

## Boundaries, dependency injection, and configuration

- Keep business rules in the layer that owns them and validate untrusted data at its trust boundary. Authentication is not authorization; enforce access where the protected resource is owned.
- Use dependency injection with lifetimes matching state and resource ownership. Avoid capturing scoped services in singletons, mutable global state, and service-locator patterns.
- Keep configuration in the established configuration/Options pattern. Validate required settings and fail clearly rather than using insecure or success-shaped defaults; follow `configuration`.
- Keep secrets out of source, client binaries, and logs. Follow the relevant API/client security skill for the application's trust boundaries.
- Keep persistence models, transport DTOs, UI models, and external-provider types separate when their responsibilities or compatibility needs differ.

## Asynchronous work, cancellation, and resource ownership

- Use asynchronous APIs for I/O and propagate `CancellationToken` through request- or user-initiated work where supported.
- Avoid `.Result`, `.Wait()`, sync-over-async, `async void` outside event handlers, and unbounded fire-and-forget work. Do not use `Task.Run` to disguise synchronous I/O.
- Handle cancellation as a normal control signal where appropriate; do not translate it into success or log every client/request cancellation as an application failure.
- Dispose resources according to ownership using `using`, `await using`, or the established lifecycle. Dispose streams, timers, subscriptions, and handles deterministically.
- Make shared mutable state and concurrent operations explicit. Use synchronization or concurrency controls only where required and define the expected consistency behavior.
- Keep CPU-heavy work and long-running operations off request/UI execution paths when necessary; use the repository's established background-work design rather than detached tasks.

## Errors and diagnostics

- Use exceptions for exceptional failures, not ordinary validation or business outcomes. Follow the repository's result/error conventions for expected outcomes.
- Catch exceptions only where the code can add meaningful context, recover, or translate at a boundary. Do not swallow failures, return fabricated success, or catch broadly just to continue.
- Preserve diagnostic context without exposing internal details to users or API clients. Do not log secrets, tokens, sensitive personal data, or full sensitive payloads.
- Follow `observability` for structured logging, correlation, metrics, and duplicate-log avoidance; log at the layer that can handle or meaningfully report the failure.
- Define time, timezone, culture, and numeric precision behavior explicitly for persisted or externally exchanged values. Prefer UTC/`DateTimeOffset` for instants and invariant formats for machine protocols.

## Data access and EF Core

- Follow the repository's persistence boundary and provider conventions. Use asynchronous query/save APIs where available.
- Project only the fields needed; use no-tracking reads where appropriate, bounded pagination for large sets, and deliberate loading to avoid N+1 queries.
- Review indexes, uniqueness, relationships, delete behavior, transactions, concurrency, and isolation against the actual data invariants.
- Parameterize data access and never build queries by concatenating untrusted input.
- Do not expose persistence entities directly as public API contracts without an explicit design decision.
- Treat migrations as reviewed source changes: inspect generated operations, assess data loss/locking/rollout impact, and follow the repository's deployment process. Do not edit applied migration history casually.

## Performance and reliability

- Measure representative behavior and identify a bottleneck before optimizing. Prefer bounded resource use and clear algorithms over speculative caching, pooling, or custom infrastructure.
- Bound input sizes, collection loads, concurrency, execution time, and memory use according to the workload.
- For remote dependencies, define timeout, cancellation, failure, and retry behavior. Follow `resilience-and-reliability`; retry only when failure conditions and operation semantics make it safe.
- Treat caches as correctness and security boundaries: define expiration/invalidation and isolate data by user/tenant when applicable.

## Verification

- Add or update focused tests for new behavior, boundaries, and meaningful failure paths using the repository's existing test framework; follow `testing`.
- Run the smallest relevant build, test, analyzer, and formatting checks. Inspect the final diff for unrelated changes, secrets, accidental public-contract changes, and generated artifacts.
- Report exactly what was verified and any environmental or platform limitations. Do not claim behavior, performance, or security properties without evidence.
