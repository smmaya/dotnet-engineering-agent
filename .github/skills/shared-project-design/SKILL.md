# Shared Project Design Skill

## Purpose
Keep shared .NET code useful, stable, and independent of implementation details.

## Suitable shared content
Depending on actual reuse:
- API request/response DTOs and transport contracts.
- Interfaces that genuinely cross project boundaries.
- Shared enums and constants.
- Small, stable value types and common abstractions.
- Validation contracts when they can be shared without coupling inappropriate layers.

## Keep out by default
- EF Core DbContext, migrations, database entities tied to persistence.
- Repository/service implementations.
- ASP.NET Core controllers, middleware, filters, or hosting configuration.
- Blazor, Avalonia, or MAUI UI components.
- Platform-specific APIs and implementations.
- Secrets, environment-specific configuration, and infrastructure clients.

## Rules
- Shared must not become a dumping ground.
- Avoid circular project references.
- Keep dependencies minimal and broadly compatible with consuming projects.
- Do not share a type merely because two types currently look similar; share when they represent the same contract or stable concept.
- Avoid leaking internal domain or persistence models into public API contracts.
- Consider client compatibility and serialization behavior when changing shared DTOs.
- Inspect all consumers before changing a shared contract.
