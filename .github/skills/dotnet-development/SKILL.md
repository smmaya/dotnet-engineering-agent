# .NET Development Skill

## Purpose
Implement modern, maintainable C# and .NET code consistent with the repository.

## Practices
- Detect and follow the repository's target framework, SDK, C# language version, nullable settings, analyzers, and formatting.
- Prefer clear, idiomatic C# and framework-supported APIs.
- Use dependency injection with appropriate service lifetimes.
- Use async APIs for I/O; propagate CancellationToken through asynchronous boundaries where appropriate.
- Avoid `.Result`, `.Wait()`, `async void` (except event handlers), and unbounded fire-and-forget work.
- Dispose resources correctly; use `using`/`await using` as appropriate.
- Validate inputs at trust boundaries.
- Use options/configuration rather than scattered configuration reads.
- Keep methods focused and names intention-revealing.
- Handle exceptions at appropriate boundaries; do not swallow exceptions or use exceptions for normal control flow.
- Avoid unnecessary packages and custom abstractions.

## EF Core
- Follow the existing persistence approach.
- Use async query and save methods.
- Be deliberate about tracking, projections, pagination, transactions, indexes, and query performance.
- Avoid N+1 queries and loading unbounded collections.
- Do not expose persistence entities directly as public API contracts without an explicit design decision.
- Review generated migrations and understand their effects before applying them.

## Compatibility
Do not upgrade frameworks or packages unless requested or necessary. Verify package compatibility against the actual target framework.
