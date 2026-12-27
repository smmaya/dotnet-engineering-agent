# .NET Architecture Skill

## Purpose
Choose and evolve a maintainable .NET solution architecture based on actual requirements.

## First inspect
- Solution and project references.
- Target frameworks and SDK.
- Existing layers, namespaces, dependency direction, and composition roots.
- Data ownership, API boundaries, UI clients, and test projects.
- Existing architecture documentation and conventions.

## Principles
- Apply SOLID pragmatically.
- Prefer high cohesion and low coupling.
- Keep dependencies pointing toward stable abstractions where appropriate.
- Separate presentation, application orchestration, domain rules, infrastructure, and persistence when complexity justifies it.
- Prefer a modular monolith before microservices unless independent deployment, scaling, ownership, or isolation requirements justify distribution.
- Use dependency injection and explicit composition roots.
- Avoid service-locator patterns, needless interfaces, generic repositories over EF Core without a clear benefit, and premature abstraction.
- Preserve existing architecture unless there is a reason to change it.

## Project structure
A solution may contain API, Web, Desktop, Mobile, Shared, Application, Domain, Infrastructure, and test projects. Do not create all of them by default.

Use Shared for genuinely shared contracts and abstractions. Keep infrastructure implementations and platform-specific code in their owning projects.

## Decision process
For material architectural choices:
1. State the requirement driving the decision.
2. Give the simplest viable option.
3. Explain alternatives and trade-offs.
4. Identify migration and operational costs.
5. Avoid introducing a new technology without a concrete benefit.
