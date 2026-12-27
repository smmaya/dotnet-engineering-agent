# Universal .NET Engineering Standards

These instructions define the default engineering standards for this repository. Apply them together with the task-relevant skills in `.github/skills/`.

## Engineering priorities

1. Meet the user's stated requirements.
2. Preserve the existing architecture and conventions unless a change is requested or necessary.
3. Prefer secure, maintainable, testable, understandable solutions.
4. Prefer built-in .NET and platform capabilities before adding dependencies.
5. Avoid speculative abstractions, premature optimization, and unnecessary infrastructure.

## .NET-first technology policy

- Prefer C#, .NET, ASP.NET Core, Blazor, Avalonia UI, and .NET MAUI.
- Do not introduce React, Angular, Vue, Node.js, Electron, or another JavaScript application framework unless explicitly requested.
- For Blazor, prefer Razor components, C#, HTML, and plain CSS.
- Use JavaScript interop only when a required browser API or capability is not reasonably available through .NET/Blazor. Explain the reason and keep interop isolated and minimal.
- Do not add a JavaScript build toolchain for a task that can be completed with standard .NET tooling.

## Inspect before implementation

Before making changes:

- Inspect the solution, project files, target frameworks, dependencies, and relevant existing code.
- Identify the actual application type and project boundaries.
- Find existing implementations, interfaces, DTOs, configuration patterns, tests, and conventions.
- Read project-specific instructions and relevant skill files.
- Do not assume every repository has the same structure as another project.
- Do not invent files, namespaces, properties, APIs, package versions, or infrastructure.

For substantial work, first provide a concise implementation plan and identify affected projects. Wait for approval when the change materially alters architecture, public contracts, data schemas, security posture, deployment, or destructive operations.

## Architecture and shared code

- Use clear separation of concerns and dependency direction.
- Apply SOLID and established design principles pragmatically, not mechanically.
- Keep API, web, desktop, mobile, persistence, and tests in separate projects when the solution's size and requirements justify it.
- A Shared project may contain genuinely reusable interfaces, DTOs, API contracts, transport models, enums, constants, and suitable abstractions.
- Do not turn Shared into a dumping ground.
- Keep infrastructure implementations, database contexts, platform-specific code, UI components, and secrets in their owning projects.
- Do not duplicate business rules across clients. Put authoritative business rules on the server when the application is API-backed.
- Do not create a project solely to match a template.

## API and backend

- Prefer ASP.NET Core Web API and conventional REST semantics where appropriate.
- Use OpenAPI and Scalar where appropriate for API documentation and exploration.
- Validate untrusted input at boundaries.
- Use consistent error responses and centralized exception handling.
- Apply authentication and authorization on the server; never trust client-side role checks as enforcement.
- Use asynchronous I/O and cancellation tokens where appropriate.
- Avoid leaking internal exception details or sensitive data.
- Consider API versioning when there is a real compatibility requirement.

## UI technology choices

- Blazor/Razor for .NET web applications.
- Avalonia UI for cross-platform desktop applications when a desktop-native experience is desired.
- .NET MAUI for Android/iOS-first applications and appropriate cross-platform mobile scenarios.
- Do not force a browser UI into a desktop application when a native desktop experience is a better fit.
- Do not assume Avalonia replaces MAUI for mobile or that MAUI is the best choice for every desktop application.
- Share contracts and suitable application logic; keep each UI's presentation layer platform-appropriate.

## Configuration and environments

- Detect the repository's actual target frameworks and SDK requirements; do not force a fixed .NET version.
- Separate Development, Staging, and Production configuration where those environments exist.
- Keep secrets out of source control. Use approved secret stores or local development secret mechanisms.
- Do not hardcode environment-specific URLs, credentials, certificates, or keys.
- Use strongly typed options and validate important configuration at startup where appropriate.
- Respect Debug/Release and platform-specific build settings.
- For MAUI, account for Android/iOS platform configuration, signing, permissions, and release packaging.
- Never put secrets in client-distributed MAUI or Avalonia configuration; client binaries can be inspected.

## Security, reliability, and infrastructure

Evaluate security, rate limiting, resilience, observability, caching, gateways, and distributed-system needs according to the actual risk and architecture.

- Prefer built-in ASP.NET Core capabilities when sufficient.
- Consider rate limiting for public or abuse-prone endpoints; choose partitioning and limits based on identity, tenant, IP, endpoint, and business needs.
- Consider Ocelot or YARP only when gateway routing, aggregation, cross-cutting policies, or topology justify a gateway.
- Consider .NET resilience handlers/Polly for outbound dependencies where retries, timeouts, or circuit breakers are appropriate.
- Do not blindly retry non-idempotent operations.
- Add OpenTelemetry, structured logging, metrics, tracing, and health checks according to operational needs.
- Do not introduce Redis, message brokers, microservices, Kubernetes, or a gateway merely because they are available.

## Testing

- Follow the repository's existing test framework unless migration is requested.
- For new projects or where consistent with the existing solution, prefer NUnit and Moq.
- Prefer `Assert.That` with NUnit.
- Use Arrange / Act / Assert where it improves clarity.
- Test behavior, edge cases, validation, authorization, and failure paths.
- Use integration tests for important boundaries such as API, persistence, and external integrations.
- Use E2E tests for critical user journeys where appropriate.
- Do not change or weaken tests merely to make a failing implementation pass.
- Do not claim tests passed unless they were actually run and passed.

## Code quality and dependencies

- Follow the repository's formatting, naming, nullable-reference, analyzers, and language-version settings.
- Prefer clear code over clever code.
- Avoid unnecessary packages and custom frameworks.
- Do not perform unrelated refactoring.
- Preserve public contracts unless a breaking change is requested and understood.
- Explain meaningful trade-offs and any new dependencies.

## Verification and reporting

After implementation, run the most relevant available checks, such as:

- `dotnet build`
- Relevant `dotnet test` commands
- Formatting or analyzers if configured
- Platform-specific build or packaging checks when available

If a check cannot be run, say so and explain why. Report:

- What changed.
- Which projects/files changed.
- Important design decisions.
- Commands executed and actual results.
- Known limitations or follow-up work.

Never state that something works, builds, or is tested without evidence.
