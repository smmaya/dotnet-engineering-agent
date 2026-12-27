# Recommended .NET Solution Structure

This is a reference, not a mandatory template. Inspect requirements and existing code before adopting it.

## API-backed multi-client application

```text
Product/
├── Product.sln
├── Directory.Build.props                 # optional shared build settings
├── global.json                           # optional SDK pinning
├── README.md
├── .github/
│   ├── copilot-instructions.md
│   ├── agents/
│   └── skills/
│
├── Product.Api/                           # ASP.NET Core API/composition root
├── Product.Web/                           # Blazor web UI, if required
├── Product.Desktop/                       # Avalonia UI, if required
├── Product.Mobile/                        # .NET MAUI, if required
├── Product.Shared/                        # shared contracts/DTOs/abstractions
│
├── Product.UnitTests/
├── Product.IntegrationTests/
└── Product.EndToEndTests/                 # only when useful
```

## Boundaries

- `Api`: HTTP endpoints, authentication/authorization configuration, application composition, API-specific filters/middleware, and references to server-side implementation projects if the solution grows.
- `Web`, `Desktop`, `Mobile`: presentation, navigation, client-side state, platform integration, and API clients appropriate to each UI.
- `Shared`: contracts genuinely shared across projects. Avoid database entities or server implementation details unless there is a deliberate, justified reason.
- Tests: test the behavior and boundaries owned by each layer.

## When the solution grows

Consider extracting projects such as:

- `Product.Application`: use cases and application-level orchestration.
- `Product.Domain`: domain model and business invariants.
- `Product.Infrastructure`: persistence and external integrations.

Do this when complexity and boundaries justify it, not automatically.

## Configuration checklist

- Development settings and local secrets.
- Staging settings if the deployment process uses staging.
- Production configuration supplied securely by the hosting environment.
- Strongly typed options and validation.
- Client API base URLs per environment/build configuration.
- MAUI platform permissions, signing, entitlements, and release settings.
- Avalonia platform-specific packaging and publishing settings.
- No secrets embedded in client applications.

## API infrastructure decision checklist

Before adding infrastructure, ask:

1. Is there one API or multiple independently deployed APIs?
2. Is the API public, private, partner-facing, or internal?
3. What identity should rate limits be partitioned by?
4. Is a gateway needed for routing, aggregation, or centralized policy?
5. Which outbound dependencies need timeouts, retries, or circuit breakers?
6. What operational logs, metrics, traces, and health checks are required?
7. Can built-in ASP.NET Core features meet the requirement?

Do not add an API gateway simply because the application has an API.
