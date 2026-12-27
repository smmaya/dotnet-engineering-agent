---
applyTo: "**/*Api*/**/*.cs,**/*Controller*.cs,**/Endpoints/**/*.cs"
---

# API-specific project instructions

- Follow the API routes, response conventions, validation, authentication, and error handling already established in this repository.
- Inspect existing endpoints and DTOs before adding or changing contracts.
- Enforce authorization on the server.
- Do not expose persistence entities or internal exceptions unintentionally.
- Update OpenAPI metadata and relevant tests when API behavior changes.
- Consider rate limiting and request-size limits based on endpoint exposure and cost.
