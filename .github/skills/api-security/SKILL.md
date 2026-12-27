# API Security Skill

## Purpose
Evaluate and implement practical security controls for ASP.NET Core APIs.

## Authentication and authorization
- Inspect the existing identity provider and authentication scheme before changes.
- Enforce authorization on server endpoints and application services as appropriate.
- Apply least privilege and resource/tenant-level authorization where needed.
- Do not trust role, tenant, or ownership claims supplied by an untrusted client.
- Protect secrets and signing keys using appropriate secret management.
- Consider token lifetime, refresh, revocation, audience, issuer, and key rotation.

## Input and transport
- Validate and normalize untrusted input.
- Enforce request body and upload size limits.
- Use HTTPS in deployed environments.
- Configure CORS for known origins; never use permissive wildcard origins with credentials.
- Avoid exposing stack traces, internal identifiers, or sensitive implementation details.
- Protect against mass assignment and over-posting by using deliberate DTOs.

## Rate limiting
- Evaluate exposure, endpoint cost, user/tenant identity, anonymous traffic, and abuse risk.
- Prefer ASP.NET Core rate-limiting middleware for straightforward single-API scenarios.
- Choose fixed window, sliding window, token bucket, or concurrency limits based on traffic characteristics.
- Partition by authenticated user, tenant, API key, or IP as appropriate; IP-only partitioning is not sufficient for every scenario.
- Define useful 429 responses and `Retry-After` behavior where appropriate.
- Consider distributed coordination only when multiple API instances require a shared limit.
- Ensure trusted proxy configuration is correct before relying on forwarded client IPs.
- Do not set arbitrary limits without understanding legitimate client behavior.

## Additional protections
Evaluate CSRF for cookie-authenticated browser flows, security headers, audit logging, data protection, upload validation, SSRF, and dependency vulnerabilities according to the application.

Never claim an API is secure based solely on adding JWT authentication or rate limiting.
