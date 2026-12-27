---
name: shared-project-design
description: Design shared .NET projects as the source of truth for common contracts, interfaces, models, and reusable code across consumers.
---

# Shared Project Design Skill

## Purpose
Use a shared project to define common types and behavior once when multiple projects genuinely use the same concept. A shared project should reduce duplication and inconsistent contracts without coupling consumers to unrelated implementation details or forcing unrelated projects to release together.

## What belongs in shared code

When the same concept, meaning, and compatibility requirements apply to multiple consumers, shared code can include:

- API request/response DTOs and other explicit transport or integration contracts.
- Interfaces and abstractions genuinely consumed across project boundaries.
- Shared models, enums, constants, and stable value objects.
- Validation contracts, serialization helpers, and small reusable implementations when they do not pull in inappropriate dependencies.

Prefer one authoritative definition for a genuinely common contract rather than copying the same type into each consumer. Keep shared types cohesive and organize them by domain or contract purpose so consumers can find and understand them.

## Decide whether to share

Before moving or creating a shared type, identify its actual consumers and ask:

- Do the consumers use the same concept and invariants, or do the types only happen to have similar fields today?
- Should changes to the type be coordinated across these consumers?
- Is the type stable enough to share, and can its dependencies and target frameworks work for every consumer?
- Is sharing it safer and clearer than keeping separate types at a boundary?

Share when one definition represents the same owned contract or behavior. Keep separate types when consumers have different meanings, validation rules, security needs, release cadence, or likely evolution—even if their shapes currently match. Avoid speculative sharing for hypothetical future reuse.

## Boundaries and dependencies

- Keep shared projects independent of consuming application projects. References should point from consumers to shared contracts, never back from shared code to consumers.
- Avoid circular project references and dependencies on UI frameworks, platform APIs, web hosting, database providers, or infrastructure unless the shared component truly requires them and every consumer can support them.
- Do not share EF Core `DbContext`, migrations, persistence entities, or repository/service implementations by default.
- A domain model may be shared only when the consumers belong to the same domain boundary and genuinely share its rules and lifecycle. Do not reuse a server's internal domain or persistence model as a client/API contract just to avoid writing a DTO.
- Keep controllers, middleware, filters, hosting configuration, Blazor/Avalonia/MAUI UI components, secrets, environment-specific settings, and infrastructure clients in their owning projects.
- Share implementation code only when behavior is truly common and the abstraction remains small, cohesive, and understandable. Do not turn Shared into a miscellaneous helper library.

## Compatibility, packaging, and verification

- Keep dependencies minimal and compatible with the supported consumers. Do not force client projects to reference server-only packages.
- Treat shared DTOs and serialized models as public contracts: consider field meaning, nullability, defaults, enum evolution, serialization behavior, and backward/forward compatibility before changing them.
- Inspect all consumers before changing a shared type. Plan coordinated changes or a compatible migration when consumers do not deploy together.
- Use a project reference when consumers are built and released together. For independently versioned repositories or releases, consider a versioned package and an explicit compatibility policy rather than copying source files without ownership.
- Test important shared behavior and serialization at the shared boundary, and build representative consumers when a change can affect their compatibility.
