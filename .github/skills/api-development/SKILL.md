# API Development Skill

## Purpose
Design and implement secure, predictable ASP.NET Core APIs.

## API design
- Follow existing routing and naming conventions.
- Use HTTP methods and status codes according to their semantics.
- Design request and response DTOs deliberately.
- Validate request data at the API boundary.
- Keep endpoint/controller code thin; delegate application work to suitable services or use cases.
- Support cancellation tokens for long-running or I/O operations where appropriate.
- Use pagination, filtering, and sorting for potentially large result sets.
- Avoid leaking internal entities, stack traces, secrets, or implementation details.

## OpenAPI and Scalar
- Maintain accurate OpenAPI metadata, response types, schemas, and security definitions.
- Use Scalar when it is already the chosen API reference/exploration UI or is appropriate for the project.
- Keep API documentation aligned with actual behavior.
- Do not expose interactive API documentation publicly in production without an intentional security decision.

## Error handling
- Prefer centralized exception handling and consistent Problem Details responses where suitable.
- Distinguish validation, authentication, authorization, not-found, conflict, throttling, and unexpected server errors.
- Log diagnostic details server-side while returning safe client-facing messages.

## Contracts and versioning
- Keep request/response contracts explicit.
- Consider versioning when compatibility across independently deployed clients requires it.
- Treat breaking changes as deliberate migrations.
- Do not silently rename or remove public fields.

## Before implementing
Inspect existing endpoints, authentication, validation, error handling, DTOs, API conventions, and tests.
