---
name: dotnet-architecture
description: Design and evolve .NET system boundaries, dependencies, and deployment architecture from verified requirements.
---

# .NET Architecture Skill

## Purpose
Choose the simplest architecture that meets verified product, security, operational, and delivery requirements. Architecture is a set of boundaries and trade-offs, not a required folder or project template.

## Understand the system before proposing changes

Inspect:

- Solution/project graph, target frameworks, SDKs, package dependencies, build/test pipelines, and deployment units.
- Existing modules/layers, dependency direction, composition roots, API and UI boundaries, data ownership, and integration points.
- Existing architecture decisions, team ownership, operational constraints, and migration history.
- Functional requirements and measurable non-functional requirements: security, availability, latency, throughput, data consistency, scale, compliance, maintainability, and deployment cadence.

Separate confirmed requirements from assumptions. Ask a focused question when a missing constraint could change a material architecture decision; otherwise state the assumption and choose a reversible, low-complexity option.

## Core design principles

- Prefer high cohesion, explicit ownership, and low coupling. Keep dependencies pointing toward stable contracts and avoid cycles.
- Separate presentation, application orchestration, domain rules, infrastructure, and persistence when those boundaries reduce real change coupling or improve testing and ownership.
- Use a modular monolith or straightforward layered solution by default. Choose microservices only for demonstrated needs such as independent deployment/ownership, independent scaling, isolation, or distinct availability/security boundaries that outweigh distributed-system cost.
- Do not add a project, layer, broker, gateway, cache, database, or orchestration platform just because it is common in a reference diagram.
- Use dependency injection at composition roots. Define interfaces where they create a meaningful boundary or test seam, not mechanically for every class.
- Avoid service locators, broad abstractions, speculative generalization, and generic repositories over EF Core without a concrete benefit.
- Preserve existing architecture unless there is a verified reason to change it. Prefer incremental migrations and keep changes compatible where practical.

## Boundaries and ownership

- Assign each module/service clear responsibility and ownership of its business rules and data. Avoid multiple components writing the same data without an explicit consistency design.
- Keep HTTP, UI, platform, persistence, and external-provider concerns at their owning boundaries. Keep transport contracts separate from persistence entities and internal domain models.
- Keep `Shared` limited to genuinely shared, stable contracts, models, abstractions, and small cohesive implementations consumed by multiple projects. Follow `shared-project-design`; do not use it as a dumping ground or a shortcut around dependency direction.
- Keep UI clients thin around presentation and client-side interaction. Enforce authoritative business rules and access control on the server when the application is server-backed.
- Make transaction and consistency boundaries explicit. Prefer local transactions within one data owner; if work crosses independent boundaries, define failure, retry, idempotency, and reconciliation behavior rather than assuming a distributed transaction.
- Treat schema changes, data migrations, and public contract changes as deliberate compatibility and rollout plans.

## Deployment and operational architecture

- Design around actual deployment and ownership boundaries, not only project boundaries. Multiple projects do not automatically require multiple services or deployments.
- Consider configuration/secrets, identity and authorization, observability, health/readiness, backups/recovery, capacity, upgrade/rollback, and incident ownership when they apply to the system.
- For remote calls, define timeout budgets, cancellation, failure behavior, and safe retry/idempotency policy. Use asynchronous messaging only when decoupling or delivery requirements justify its operational cost.
- Choose storage, caching, and scaling approaches from data access patterns and measured/expected load. Profile and establish bottlenecks before adding distributed infrastructure.
- Keep security and resilience controls at the boundaries that own the risk; do not assume a gateway or client-side check replaces service-side enforcement.

## Architecture decision process

For material choices:

1. State the requirement or constraint driving the decision and distinguish facts from assumptions.
2. Present the simplest viable option and reasonable alternatives.
3. Explain trade-offs across complexity, security, performance, reliability, delivery, and operations.
4. Identify affected projects, dependency/data migrations, compatibility risks, and rollout/rollback approach.
5. Prefer reversible decisions when uncertainty is high; document significant decisions and the conditions that would justify revisiting them.

Do not implement a material architectural change before explaining its risks and obtaining the approval required by the user or repository workflow.

## Verification

- Review project references and package dependencies for cycles, accidental coupling, and unintended dependency direction.
- Use focused tests for module contracts and integration boundaries. Add architecture tests only when they enforce an important, stable rule.
- Verify relevant build, test, deployment, migration, and operational assumptions. Do not claim an architecture is scalable, secure, or highly available without evidence from the design and its verification.
